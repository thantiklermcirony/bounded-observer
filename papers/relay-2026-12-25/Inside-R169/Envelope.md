# Can a return measurement identify the edge of a physical cone?

**R169 · A conditional test in three directions, a stability bound and sharp failures**

[Overview](README.md) · [Checks](Checks.md) · [Numerical replay](envelope.py) · [Transcript](envelope.txt)

Imagine measuring how fast an observer could move while every listed excitation would still cost nonnegative energy. Adding a second set of waves twice as fast can leave this whole answer unchanged. The slower waves already set the limit. R167, *Gravity*, exhibited precisely this failure.

Here the observer also measures the probability of returning to a prepared state. Under the hypotheses below, the return and the energy limit together can certify that **every mode of the measured generator uses the same quadratic cone**. In three dimensions three independent momentum lines suffice. Two can fail. The timer need never display a number.

The number of lines counts return settings. The energy inequalities used as input apply in a neighborhood of each line. Treating them as three extra point measurements would invalidate the argument.

## 1. What is supplied

Use a real vector space of momenta of dimension $d\ge2$. Its dual consists of velocity functionals. There is no initial norm on momentum space. Let $A(p)$ be a real-linear Hermitian matrix function on a fixed finite internal space of size $N$. It can include multiple carriers and couplings. All conclusions concern this entire specified sector, or a homogeneous leading symbol if the hypotheses hold only in a scaling limit.

Require $A(q)$ nonsingular at every nonzero $q$. Its positive and negative multiplicities are each $N/2$. Indeed the count is locally constant on connected punctured momentum space, and reversing momentum exchanges the signs. A sign-balanced split can instead be imposed separately on the tested lines, with an extra nondegeneracy check for the final form.

A velocity $v$ is admissible for these modes when, for each $q$, every positive eigenvalue obeys $\lambda(q)\ge v(q)$ and every negative one obeys $\lambda(q)\le v(q)$. The second inequality uses a positive hole cost at momentum $-q$. This is a physical identification of both signed branches. In the equilibrium interpretation, one uses positive log costs $b_v(\omega-v(q))$ with $b_v>0$ in the interior. Different preparations can give different $v$. We make no assertion that a single moving reservoir is in thermal equilibrium for multiple time evolutions. See [Sewell on this distinction](https://arxiv.org/abs/0808.0803).

For each basis momentum $e_i$ supply two admissible functionals $v_i,w_i$ with

$$
v_i(e_i)=a_i>0,\qquad w_i(e_i)=-b_i<0,\qquad D_i=a_i+b_i.
$$

They can be limiting bounds. For instance, on a closed bounded admissible region $V$ with zero in its interior, maximize and minimize $v(e_i)$ over $V$. It suffices for the exact proof that each supplied pair obeys the inequalities in a full neighborhood of $e_i$. Equality at the two endpoints will actually follow from the test. Observation along a line alone does not supply transverse admissibility.

**Calibration.** The reader must independently realize a two-level reference of gap $D_i$ in the generator's frequency units. One possible input is a calibrated difference of two phase readings $\omega-v_i(e_i)$ and $\omega-w_i(e_i)$ of the same transfer. Converting such records into a coherent reference requires matched gains and a physical frequency comparison. Unknown positive row factors in log costs cannot simply be discarded for that step. The pair need never send a detector at a limiting speed if its difference can be established independently. Fitting a separate reference to each return after seeing the result would empty the test of content.

## 2. Comparing two binary readings with an unread timer

For one setting write $A=A(e_i)$ and $D=D_i$. Prepare a purification of a state $\rho$ of full rank and leave the purifying subsystem idle. Evolve the measured part, then project onto the preparation. This unitary entanglement fidelity is an established observable. See [Nielsen](https://arxiv.org/abs/quant-ph/9606012) and the programme's [R160](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/relay-2026-12-25/Inside-R160/README.md). For duration $t$ the probability of return is

$$
S(t)=|\mathrm{Tr}(\rho e^{-itA})|^2
=\sum_{j,k}p_jp_k\cos(t(\lambda_j-\lambda_k)),
$$

where $p_j$ are the diagonal weights of $\rho$ in an eigenbasis. The weights need no detailed calibration, but the two sign populations $\pi_+,\pi_-$ must be known. With $\rho=I/N$ these are each one half. Otherwise one can supply an independent sign measurement. The reference uses a superposition of its two levels with these same populations. Relative phases of preparation are immaterial for the ideal return.

Let $T$ be any nonnegative finite random duration with positive probability of a nonzero value. Even a fixed unknown positive duration works. Draw $U$ independently as the minimum of three independent uniforms on $[0,1]$. Multiply each entire generator by $U$, using the same joint law of $U,T$ for system and reference. A homogeneous generator also permits momentum $Ue_i$ with a fixed preparation. The reference gap must scale with it. This requires reproducible relative control even though the elapsed time is unread. The two experiments can use separate trials.

Put $f(x)=1-\mathbb E\cos(UTx)$ for $x\ge0$. It vanishes at zero and is strictly increasing. To see this, the density of $U$ is $3(1-u)^2$ and its cosine transform for $z>0$ is

$$
K(z)=6(z-\sin z)/z^3,\qquad
K'(z)=-6[z(2+\cos z)-3\sin z]/z^4.
$$

On $(0,\pi]$ the bracket starts at zero and has derivative $4\sin(z/2)(\sin(z/2)-(z/2)\cos(z/2))>0$ by one more differentiation of the inner factor. Beyond $\pi$ the bracket is at least $z-3>0$. Thus $K$ strictly decreases from one. Averaging $1-K(Tx)$ preserves strict increase. An alternative with no scaling is an exponential duration of common mean $\tau>0$, for which $f(x)=\tau^2x^2/(1+\tau^2x^2)$.

Let $L$ and $L_0$ denote mean failure to return for the system and reference. Then

$$
L=\sum_{j,k}p_jp_k f(|\lambda_j-\lambda_k|)
\ \ge\ 2\pi_+\pi_-f(D)=L_0. \tag{1}
$$

Each opposite-sign pair has gap at least $D$ and all other terms are nonnegative. Since all weights are positive, equality requires every opposite pair to have gap exactly $D$. This forces all positive eigenvalues to be $a_i$ and all negative ones to be $-b_i$. These values conversely give equality. This measures a probability difference using repetitions, not the outcome of a single run.

For the two speeds 1 and 2 on a unit line, equal weights and the compact random control at $T=2$, the failure probabilities are about 0.435873 for the system and 0.277025 for the unit-speed reference. The [calculation](envelope.txt) gives a gap above 0.15, with the same slow envelope as a single-speed model.

## 3. The full operator follows from a basis

Assume equality in (1) on each basis line. Write $A_i=A(e_i)$, $s_i=(a_i+b_i)/2$, $\alpha_i=(v_i+w_i)/2$ and $\beta_i=(v_i-w_i)/2$. The last two are linear functionals. Define

$$
F_i(q)=(A(q)-v_i(q)I)(A(q)-w_i(q)I)
=(A(q)-\alpha_i(q)I)^2-\beta_i(q)^2I .
$$

Both factors are functions of the same Hermitian matrix. Each eigenvalue lies above both velocities or below both. Thus $F_i(q)$ is positive semidefinite, and (1) gives $F_i(e_i)=0$. In each vector state the scalar quadratic $F_i(e_i+tq)$ therefore has zero linear term. This proves an **operator** identity for the mixed coefficient, even in degenerate eigenspaces. With $S_i=\mathrm{sign}(A_i)$ one has $A_i-\alpha_i(e_i)I=s_i S_i$ and $\beta_i(e_i)=s_i$. Hence

$$
S_i(A(q)-\alpha_i(q)I)+(A(q)-\alpha_i(q)I)S_i=2\beta_i(q)I .
$$

Compress onto the positive and negative eigenspaces of $S_i$. There $A(q)$ compresses respectively to $v_i(q)I$ and $w_i(q)I$. The equal ranks imply that **every midpoint is the same linear drift** $\ell(q)=\mathrm{Tr}(A(q))/N=\alpha_i(q)$. In particular, if two independently supplied midpoints disagree even transversely, exact equality on both lines is impossible.

Now let $C(q)=A(q)-\ell(q)I$. For each $i$,

```math
\tfrac12\{C(e_i),C(q)\}=s_i\beta_i(q)I.
```

Linearity extends this to all first arguments. Thus

$$
C(q)^2=G(q,q)I,\qquad G(p,q)=\frac{1}{N}\mathrm{Tr}(C(p)C(q)).
\tag{2}
$$

The bilinear form is positive definite. A zero would make $A(q)$ scalar, contradicting the two signs for nonzero $q$. These signs also imply $|\ell(q)|<\sqrt{G(q,q)}$. We have recovered the entire characteristic spectrum $\ell(q)\pm\sqrt{G(q,q)}$, with no preferred angles inserted. The witness rows determine the cross terms directly by $G(e_i,q)=s_i\beta_i(q)$. Symmetry in $i,j$ supplies further consistency checks.

In [R146 §2](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/relay-2026-12-25/Inside-R146/README.md), using just the spectra required axis and pair-sum tests. Here the transverse inequalities provide information that those extra lines supplied. The reduction in return settings is conditional on stronger input.

### What this identifies physically

The full admissible velocity set of the specified modes is now the ellipsoid

```math
V_A=\{v: |(v-\ell)(q)|\le\sqrt{G(q,q)}\text{ for all }q\}.
```

Indeed these are exactly the two sign inequalities. If the original $V$ is generated by just these modes, $V=V_A$. Conversely (2) with these signs and $V=V_A$ gives equality in (1) on every line when the support endpoints are used. If other transfers impose extra inequalities, one can conclude only $V\subseteq V_A$ in general. In two dimensions start with the unit disk, then impose $v_1+v_2\le 6/5$. Both extrema on each coordinate are unchanged although the diagonal is cut. A full-dimensional ellipsoid inside the disk touching both ends of both axes would instead equal the disk, by the same quadratic tangency argument applied to its support functions.

For a translation-invariant first-order wave governed by $A$, the positive sheet has group velocity $\ell+G(q,\cdot)/\sqrt{G(q,q)}$. These velocities sweep the boundary. An upper bound for the actual propagation follows from the conservation of $|\psi|^2$ under $\partial_t\psi+\sum A_i\partial_i\psi=0$. Its current through a plane with covector $p$ is $\psi^\dagger A(p)\psi$, at most $(\ell(p)+\sqrt{G(p,p)})|\psi|^2$. Integrate over the half-space beyond a plane moving at that rate and the exterior mass cannot increase.

There is a cost to realizing the boundary. For example fix nonzero $q$ and a positive eigenvector there. Modulate that vector by a normalized smooth compactly supported envelope of width $R$ and the plane phase at $q$. The negative projection of this initial packet has norm $O(1/R)$ since the spectral projection is smooth near $q$. For the positive part a first-order expansion of its phase about $q$ gives a translation by the indicated velocity, with norm error $O(t/R^2)$. In detail, in a fixed neighborhood the phase remainder is bounded by a constant times $t|k-q|^2$, and the fourth momentum moment about $q$ scales as $R^{-4}$. The outside tail decays faster than every inverse power of $R$ by smoothness. Any fixed auxiliary coordinates serve for these estimates. With $R=t^\gamma$ for $1/2<\gamma<1$ nearly all the squared norm arrives within a sublinear receiving region. This uses growing devices, controllable envelopes and a readout of that region. It proves no universal statement about a fixed finite receiver.

These conclusions are local to the given generator. For an effective pencil derived near zero momentum, the control, energy bounds and flight-time approximation each need separate validation. Other modes away from the expansion point can carry signals faster.

## 4. Stability and the cost of an unseen mode

Write the deviations past the anchors as $\lambda_j=a_i+x_j$ on the positive side and $\lambda_k=-b_i-y_k$ on the negative side, with $x_j,y_k\ge0$. For a proposed tolerance $\delta>0$ put $\Delta f=f(D_i+\delta)-f(D_i)>0$. Let $q_+,q_-$ be the conditional weight on each sign deviating by at least $\delta$. Counting the opposite-sign pairs containing at least one such mode gives

$$
L-L_0\ \ge\ 2\pi_+\pi_-(q_++q_--q_+q_-)\Delta f .
\tag{3}
$$

A single such mode of weight at least $\mu$ produces excess at least $2\mu\min(\pi_+,\pi_-)\Delta f$. In particular the uniform trace gives $\Delta f/N$. A second reference at gap $D_i+\delta$ measures the needed increment without knowing $T$. An upper confidence bound on the excess below this threshold, using a lower confidence bound for the increment, excludes such a mode. No distribution-free numerical gap is available when all times can be arbitrarily short. Unknown small weights can also hide an arbitrarily bad outlier.

### From measured tolerances to an operator estimate

Use the full directional inequalities at all tested basis momenta for each supplied pair, in addition to the local assumptions of Section 1. Suppose every deviation on line $i$ is at most $\delta_i$. Put $R_i=D_i+\delta_i$, $h_i=\sqrt{\delta_i R_i}$ and let $\tau$ denote normalized trace. Then $0\le F_i(e_i)\le h_i^2 I$. At $e_j$, each witness value lies between $-b_j-\delta_j$ and $a_j+\delta_j$ by admissibility. Thus $0\le F_i(e_j)\le R_j^2 I$. Use global admissibility on the two-dimensional planes for the following mixed bound. For the symmetric bilinear polarization $B_i$ of $F_i$,

```math
\|B_i(e_i,e_j)\|\le h_i R_j.
```

This follows by scalar Cauchy–Schwarz in each vector state and the Hermitian norm formula. Write $Y_j=A_j-\alpha_i(e_j)I$, $r_j=\tau(Y_j)$ with $i$ fixed. Then $`\|Y_j\|\le R_j`$ and $Y_i=s_iS_i+E_i$ with $`\|E_i\|\le\delta_i`$ and $E_i$ commuting with $S_i$. Taking the trace of $S_i B_i(e_i,e_j)$ gives $s_i r_j+\tau(S_iE_iY_j)$ since $\tau(S_i)=0$. Hence $|r_j|\le(h_i+\delta_i)R_j/s_i$ and directly $|r_i|\le\delta_i$.

Subtract the trace part of $B_i(e_i,e_j)$. This costs at most twice its norm. To obtain the trace-free part of the symmetric product of $C(e_i),C(e_j)$ one further subtracts $r_i C(e_j)+r_j C(e_i)$. Each $`\|C(e_j)\|\le R_j`$ by the spectral diameter. Consequently, for $p=\sum p_i e_i$,

```math
\|C(p)^2-G(p,p)I\|\le
\sum_{i,j}|p_i p_j|R_j
\left(2h_i+\delta_i+\frac{(h_i+\delta_i)R_i}{s_i}\right).
\tag{4}
```

Here $G$ still uses the actual trace as in (2). This bounds departure from a common square. Reconstructing the numerical entries of $G$ separately also needs calibration.

**The square root in the stability order can be necessary.** In two dimensions give the two blocks the Pauli symbols with eigenvalues $\pm|M_\pm p|$, where

```math
M_\pm=\begin{pmatrix} c & \pm u\\0&1\end{pmatrix},
\qquad c=\sqrt{1+u^2}.
```

Use the two coordinate projections and their negatives as admissible witnesses. Each row $v$ satisfies $|M_\pm^{-T}v|\le1$, so the inequality holds in every direction. The actual common admissible set has unit support on both axes. For example its two ellipses are mirror images, so an axial maximum can be attained on the axis by averaging and the inverse-transpose bound is an equality there. The spectral deviations on both axes are only $c-1=u^2/(c+1)$, yet the two squared speeds at $(1,1)$ differ by $4cu$. Thus in general the directional error in (4) cannot scale linearly with the measured axial deviations.

### Practical error sources

With $n$ independent paired trials the difference of the two binary failures lies in $[-1,1]$ per trial. Its average has variance at most $1/n$. The probability of absolute error at least $z$ is at most $1/(nz^2)$ by Chebyshev. Add probability bounds across settings and include separate systematic allowances. For bounded duration $`T\le T_*`$, changing $U$ by at most $\eta$ shifts (1)'s excess by at most $`\eta T_* (\mathrm{diam}(\mathrm{spec}\, A_i)+D_i)`$ by the cosine derivative. The exact comparison permits no upper speed bound, but this particular control error estimate requires one. A systematic mismatch of delay laws can imitate excess or mask it entirely.

## 5. What can give a false answer?

**One missing line.** In three dimensions take Pauli matrices $X,Y,Z$ and

$$
A(p)=p_1 X\otimes I+p_2Y\otimes I+p_3Z\otimes\mathrm{diag}(1,2).
$$

The two positive energies are $|p|$ and $\sqrt{p_1^2+p_2^2+4p_3^2}$. The slow block fixes the entire admissible ball and the fast block changes none of it. Every test in the first two coordinates' plane passes. The third fails. Rotate the construction to miss any given plane. In arbitrary dimension the same example uses $d$ mutually anticommuting Hermitian involutions, for instance $Z$ in the preceding tensor slots, $X$ in slot $i$ and identities after. Multiply only the final direction by the extra diagonal factor on a new two-level space. A set of return momenta that fails to span cannot suffice even with the entire admissible region known.

**Missing or misweighted states.** A preparation supported only on the slow block hides the extra speed. Even full support can fool a reference with the wrong sign weights. Use energies $-2,-1,1,2$ with equal weights within each sign but $\pi_+\pi_-=17/144$. For an exponential delay of mean one, [exact arithmetic](envelope.txt) gives failure $2/5$, exactly that of a balanced gap-two reference. The correctly weighted reference gives $17/90$.

**A discrete substitute.** With $T=2\pi$ and $U$ taking any of the values $j/16$, the extra levels $\pm17$ have the same phases as $\pm1$. Every return of the equally weighted four-level example then agrees with its ideal reference on this grid. Exact continuous random control is a substantive assumption.

**The energy origin.** Adding a different linear scalar drift to each carrier leaves its return probability unchanged. The separate positive and hole inequalities relative to the same witness rows disallow such shifts at saturation. Unknown sector-specific chemical potentials or unmatched units require their own calibration.

**Unobserved dynamics.** A successful test fixes a common characteristic square within the supplied class. It leaves multiplicities, the microscopic implementation and lower-order interactions undetermined. A scalar component can also be hidden from pointwise return probabilities. The physical task is to justify the shared moving energy comparisons, excitation coverage, effective linearity and return preparations from the same underlying dynamics. No physical measurements enter this example.
