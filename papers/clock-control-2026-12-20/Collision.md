# The price of a collision that reads a phase

[Energy reference](Reference.md) · [Sealed clocks](Sealed.md) · [Moving layers](ShellMotion.md) · [Checks](Collision.py) · [Output](Collision.txt)

A massive tag can carry the extra energy in a clock. Two incoming light particles can carry it instead. To read the relative phase of these alternatives we need a collision that can exchange that energy coherently. Keeping the **sum** of the two momenta small is easy. How can we also change their **difference** by the required amount and have them meet the tag?

**[P] Conditional switch theorem.** In the three-dimensional quantum model below the incoming alternatives have identical joint distributions of conserved energy and three-momentum. The place and time of their encounter are localized by wave packets. One finite-range, time-independent interaction converts an arbitrary equatorial phase read to a tag population read. At the specified scales its error in the binary mean is below $2\cdot10^{-7}$. This holds even with an untouched auxiliary system entangled with the input. The action on the two input amplitudes is close to a reversible rotation, with the carriers retained.

**The cost is in the interaction.** Remove a rapid spatial oscillation from the same vertex and the phase contrast falls below $10^{-16}$ through the read window. The result assumes that the interaction can be made with that oscillation. It uses one time coordinate, ordinary space, a fixed orientation and positive relativistic free energies. It gives neither a boost law for the interaction nor a local stress tensor. The wave and body of [MixedSignal](MixedSignal.md) are absent during this isolated calculation. No measured data enter.

## 1. Where the three particles meet

Take two distinguishable massless particles at $x_1,x_2$ and a massive tag at $X$. Write $z$ for the chosen longitudinal axis and set

```math
 q=(x_{1z}-x_{2z})/2,\quad c=(x_{1z}+x_{2z})/2,\quad
 p_q=p_{1z}-p_{2z},\quad v=p_c=p_{1z}+p_{2z}.
```

Use unitary coordinate changes throughout, absorbing the constant Jacobian. Write $P$ for tag momentum and $\kappa_i$ for transverse particle momenta. In units with light speed and $\hbar$ equal to one choose

```math
 \begin{gathered}
 M_+=17\cdot 10^{49},\quad M_-=3\cdot 10^{49},\quad
 D=M_+-M_-,\qquad T=5/4,\quad w=10^{-14},\\
 (B,L)=(2\cdot10^{26},10^{-8})\quad\text{or}\quad
 (2\cdot10^{38},10^{-14}).
 \end{gathered}
```

The masses, time and first baseline carrier energy $B$ follow [Reference](Reference.md). The transverse packet width $L$ can be reduced here by increasing $B$. Define $K_+=B$, $K_-=B+D$ and $E_0=M_++B$. On square integrable three-particle wave functions with two tag components use

```math
 \begin{aligned}
 (H_0)_s&=\sqrt{M_s^2+|P|^2}+|p_1|+|p_2|,\qquad s=+,-,\\
 H&=H_0+V,\quad
 V=g(q)h\,R(q)G R(q)^\dagger,\qquad
 R(q)=\mathrm{diag}(e^{iK_+ q},e^{iK_- q}),\\
 g(q)&=\frac{4}{3w}\cos^4\!\frac{\pi q}{2w}\ 1_{|q|\le w},
 \qquad G=\frac{i\pi}{4}ZO.
 \end{aligned} \tag{1}
```

Here $Z$ reads the tag sign and $O$ is any equatorial Pauli matrix, so $G$ is Hermitian, $`\|G\|=\pi/4`$ and $U=e^{-iG}$ satisfies $U^\dagger ZU=O$. The function $g$ has integral one. The scalar cutoff $h$ depends only on $c-X_z$ and $x_{i\perp}-X_\perp$. Take a product of factors equal to one up to absolute coordinate difference $2w$ longitudinally and $2L$ transversely, falling linearly to zero at $3w$ and $3L$ respectively. Each particle is thus within $4w$ longitudinally and $3L$ in each transverse direction of the tag wherever (1) acts. No switch time or location is inserted into $H$.

The bounded Hermitian potential has norm below $2/w$. Thus $H$ is self-adjoint on the free domain and bounded below by $M_- -2/w>0$. It commutes with simultaneous translations. The energy including $V$ and the total momentum $P+p_1+p_2$ are exactly conserved. The upper off-diagonal factor $e^{-iDq}$ translates the two longitudinal momenta by $-D/2,+D/2$ before the finite envelope broadening. A change from low to high tag mass draws energy from both particles. Dependence on their centre relative to the tag permits recoil.

## 2. The transport comparison

Use the normalized one-coordinate envelope

```math
 a_d(x)=\frac{8}{\sqrt{35d}}\cos^4\!\frac{\pi x}{2d}\ 1_{|x|\le d}.
```

Its derivative norms through order four are at most $(7/d)^j$ at order $j$. This follows from its three cosine terms of frequencies at most $2\pi/d$ and the vanishing boundary traces through order three. Take the product $A$ of these envelopes at width $w$ in $c$ and all three tag coordinates and at width $L$ in the four transverse particle coordinates. In particular the centre $c$ is localized. The total longitudinal momentum has a spread.

For a unit two-component input $\xi$, first compare with $J_0\xi=R(q)a_w(q+T)A\xi$. In the frame obtained by removing $R$, replace the free Hamiltonian by $E_0+p_q$. In this auxiliary equation $q$ advances at unit speed, and $h=1$ throughout the packet support. The solution in the original frame for $t\ge0$ is

```math
 \Psi(t)= e^{-i E_0 t}R(q)a_w(q+T-t)A
 \exp\!\left(-iG\int_{-\infty}^q g(r)\,dr\right)\xi . \tag{2}
```

The initial interval lies wholly to the left of the switch. For $t\ge T+2w$ the rotation is exactly $U$ over the packet. Dropping the rotation gives the free transport comparison. The auxiliary spectrum is unbounded below. Both comparisons will be used only for error estimates.

**Dispersion estimate.** In a component with carrier phase removed let $u$ be the longitudinal momentum conjugate to $q$. The intended positive longitudinal magnitudes are $r_i=(K_s+u\pm v)/2$, with $p_{1z}=r_1$, $p_{2z}=-r_2$. Write $z_i=u\pm v$. Pointwise,

```math
 0\le\sqrt{r_i^2+|\kappa_i|^2}-r_i
 \le 2|\kappa_i|^2/B+2|z_i|\,1_{|z_i|>B/2}. \tag{3}
```

For $|z_i|\le B/2$ use $r_i\ge B/4$. Otherwise use $`2(-r_i)_+\le |z_i|`$ and $|\kappa_i|\le 2|\kappa_i|^2/B+B/8$. Thus even components travelling the wrong way are counted.

The $`j`$th derivative of the rotation in (2) is bounded by $(10/w)^j$ through order four. Differentiate its first-order equation and use $`\|g^{(k)}\|_\infty\le 2\cdot7^k/w^{k+1}`$. The successive dimensionless bounds are $2,18,190,2410$. Hence the fourth derivative in either direction $\partial_q\pm\partial_c$ of the demodulated state has norm at most $(24/w)^4$ by the product rule. Each tail term in (3) therefore costs at most $16(24/w)^4/B^3$. The kinetic energy correction of the tag is at most $|P|^2/(2M_-)$. Set

```math
 \Delta_*=\frac{147}{2M_-w^2}+\frac{392}{BL^2},\qquad
 \epsilon=\Delta_*+\frac{32(24/w)^4}{B^3}<2\cdot 10^{-8}. \tag{4}
```

The factors $147$ and $392$ count the three tag coordinates and four transverse coordinates via the second derivative bound. Equations (3)–(4) bound the norm of the residual $(i\partial_t-H)\Psi$ by $\epsilon$. The free comparison obeys the same bound with $H_0$. Unitary variation of constants gives vector error at most $t\epsilon$ for either evolution from $J_0$.

## 3. Match the energy and the momentum exactly

The rest energies cancel in (2), but a moving heavy tag and a moving light tag with the same momentum have different kinetic energies. To keep coherence even under a common unknown time shift of the whole experiment, match the full free energies. A time shift also shifts the read window.

Write $y=(v,P,\kappa_1,\kappa_2)$ for the spectator momenta. On the box $|u|\le B/4$, $|v|,|P|\le B/4$, $|\kappa_i|\le B/32$, define the energy above $E_0$ by

```math
 E=F_s(u,y)=u+\delta_s(u,y),\quad
 \delta_s=\sqrt{M_s^2+|P|^2}-M_s+
 \sum_i\left(\sqrt{r_i^2+|\kappa_i|^2}-r_i\right).
```

In this box, with $\kappa^2=|\kappa_1|^2+|\kappa_2|^2$,

```math
 0\le\delta_s\le d(y)=|P|^2/(2M_-)+2\kappa^2/B<B/64,\qquad
 0\le 1-\partial_u F_s\le 4\kappa^2/B^2\le1/128. \tag{5}
```

In particular $|E|\le B/8$ has a unique preimage $u_s(E,y)$ there. Let $f=\widehat a_w$ use the unitary Fourier convention. Let $\chi(E)$ equal one up to $|E|=B/16$, then fall as a cosine squared over the remaining distance to $B/8$, with zero outside. Write $Y(y)$ for the spectator box indicator. Use the **same** normalized packet in $E,y$ for either component,

```math
 \mathcal B(E,y)=C\,e^{iET}\chi(E) f(E)Y(y)\widehat A(y).
```

The isometry $J$ into the free incoming space assigns amplitude $`\xi_s\sqrt{\partial_u F_s}\,\mathcal B(F_s(u,y),y)`$ at physical $p_q=K_s+u$, zero outside the box. The total momentum depends only on $y$. The joint energy and total momentum spectral measure compressed by $J$ is a scalar measure times the identity on the two input amplitudes. Both particles are on their positive free mass shells with the intended longitudinal directions.

**Cost of matching.** The sum of the $L^2$ tail bounds from the energy cutoff and the spectator cutoffs is

```math
 \eta=(16/B)^2\,49/w^2+
 (4/B)^2\,196/w^2+(32/B)^2\,196/L^2<10^{-20}.
```

This follows by bounding the norm in each discarded tail by the second momentum moment in vector norm divided by the threshold squared. Normalization changes the vector by at most $\eta$, and $C<2$. To compare $J$ with $J_0$, remove the normalization and the energy cutoff inside the box at a cost at most $2\eta$. Outside the box $J_0$ costs at most $\eta$. Inside, the replacement of the square root Jacobian by one costs at most $2\cdot 784/(B^2L^2)$ by (5), using $`\|\kappa^2\widehat A\|_2\le196/L^2`$ and the inverse Jacobian bound. For $b(u)=e^{iuT}f(u)$ one has $`\|b'\|_2\le T+w`$. In $b(u+\delta_s)-b(u)$ integrate the derivative along $u+\theta\delta_s$ for $0\le\theta\le1$. The Jacobian is at least $127/128$ throughout. Since $`\|d\,\widehat A\|_2\le\Delta_*`$,

```math
 \|J-J_0\|\le
 \alpha=3\eta+1568/(B^2L^2)+2(T+w)\Delta_*<5\cdot10^{-8}. \tag{6}
```

Thus the exact energy match changes the compact comparison packet only slightly in norm. It introduces tails, so initial separation alone does not establish an exact match for the **interacting** energy.

## 4. Interacting incoming and outgoing packets

For completeness, define wave operators $W_\pm=\lim_{t\to\pm\infty}e^{itH}e^{-itH_0}$ on the free subspace described by the energy and spectator boxes in section 3. Here the signs on $W$ denote future and past. In this section they do not label tag masses. We need their existence only on this subspace and do not assume completeness.

At fixed $y$, the inverse transform in $q$ of a freely moving component of $J$ uses the phase
$$
 e^{i(K_s+u_s(E,y))q-iE(t-T)}
$$
up to the common rest phase. Its energy amplitude includes the factor $\sqrt{\partial_E u_s}$. On $|q|\le w$ the second energy derivative of
$$
 C\sqrt{\partial_Eu_s}\ e^{iu_s q}\chi(E)f(E)
$$
has $L^2(dE)$ norm at most $200w^2$, uniformly in $y$. To see this, differentiating the dispersion gives $|\partial_u^2F_s|\le 1/(32 B)$ and $|\partial_u^3F_s|\le3/(16 B^2)$. The first three inverse derivatives are bounded by $2,1/(4B),4/B^2$. Through order two the square root Jacobian has derivatives bounded by $2w^j$, the exponential by $(3w)^j$, and the cutoff by $w^j$ since $`26/B<w`$ and $`1300/B^2<w^2`$. The Fourier envelope has derivative norms at most $w^j$ by its original position support. The product rule gives $2C(1+3+1+1)^2w^2<200w^2$.

Apply Plancherel in $t$ at each $q$, then integrate over $|q|\le w$ and all $y$. This controls the norm of $(t-T)^2 1_{|q|\le w} e^{-itH_0}J\xi$ in time and space by $200w^2\sqrt{2w}$. On either time tail a distance $a$ or more from $T$, Cauchy–Schwarz and $`\|V\|\le2/w`$ give

```math
 \int_{\text{one tail}}\|V e^{-itH_0}J\xi\|\,dt
 \le 400\sqrt{2/3}\,(w/a)^{3/2}
 <4\cdot10^{-18}\qquad(a\ge 1/4). \tag{7}
```

This proves existence on these packets by integrating the derivative in the definition of $W_\pm$. Smooth energy profiles compactly supported inside the interval with square integrable spectator dependence give the same convergence with packet-dependent constants. They are dense, so the limits extend isometrically. Shifting the limit parameter shows that $W_\pm$ intertwine free and interacting time translations. They also intertwine spatial translations. In particular $W_-J$ gives the claimed exactly matched interacting energy and total momentum laws.

Now take the true input $W_-J\xi$ at time zero. Its distance from $J\xi$ is below $4\cdot10^{-18}$ by (7). Until $t=1.5$ the true state is within

```math
 4\cdot10^{-18}+\alpha+1.5\epsilon<8.1\cdot10^{-8}
```

of (2). Thus at encounter the probability of lying outside the compact comparison support is below $7\cdot10^{-15}$. At every $T+2w\le t\le1.5$ the binary population mean differs from $\langle\xi,O\xi\rangle$ by less than $2\cdot10^{-7}$. Comparing at $1.5$ also to the outgoing packet $W_+JU\xi$, using the free version of (4), (6) and the future version of (7), proves

```math
 \|W_-J-W_+JU\|<2\cdot10^{-7}. \tag{8}
```

This bounds the full outgoing amplitude error, including possible leakage. Unitary inversion has the same error on the corresponding ideal outputs. These are operator bounds on the encoded space and survive tensoring with an untouched auxiliary system. For a balanced superposition one may vary the relative phase so that the ideal population mean ranges from $-1$ to $1$. Half the peak-to-peak swing, our phase contrast, exceeds $1-2\cdot10^{-7}$.

## 5. Remove the patterned exchange

A negative control tests what purchased the swing. In $V$ alone replace $R$ by $\mathrm{diag}(1,e^{iD' q})$, leaving the masses and free input packets unchanged. Let $H'$ be the new Hamiltonian. The argument for (7) is unchanged, so for each device one may use the same free incoming data at past infinity. Write $\Pi_-$ for the low-mass projector and set $Q=p_q-D'\Pi_-$. Then

```math
 \|[Q,H']\|\le \|g'\|_\infty\|G\|\le 14/w^2,\qquad
 \left\|[Q,e^{itH'}Ze^{-itH'}]\right\|\le 28t/w^2
 \quad(t\ge0).
```

The modulation derivative cancels the tag commutator. The remaining bound follows by integrating the commutator with the propagator. Equivalently conjugate by the $Q$ translations, which change only the smooth longitudinal envelope of the vertex. On the two free inputs $J|+\rangle,J|-\rangle$ the vector deviations of $Q$ from $B,B+D-D'$ respectively are at most $`2(7/w+\Delta_*)<15/w`$ by (5) and $u_s=E-\delta_s$. Insert $Q$ to either side of the evolved $Z$ in the off-diagonal matrix element. Its absolute value gives the half swing for balanced inputs. Including (7) at launch, for $D'\ne D$ the contrast through $t=1.5$ is bounded by
$$
 \frac{30/w+42/w^2}{|D-D'|}+8\cdot10^{-18}.
$$
At $D'=0$ this is below $10^{-16}$. The estimate is uninformative sufficiently close to resonance. It rules out the smooth version of this switch on the stated time interval.

**A sufficient tuning window.** Near the designed $D$ one can instead bound the extra residual of (2) in the new model. On the vertex support the phase difference costs at most $|D-D'|w$ in the off-diagonal entry of a unit-norm exchange matrix. The compact trajectory can touch the vertex for at most $4w$ in all. Thus the extra vector error is at most

```math
 4w\,\frac{4}{3w}\,\frac{\pi}{4}|D-D'|w
 =\frac{4\pi}{3}|D-D'|w .
```

The initial tail bound (7) still holds. For $|D-D'|\le10^8$ the total binary mean error is below $9\cdot10^{-6}$. This is a sufficient relative precision of about $7.1\cdot10^{-43}$, with no claim that such extreme precision is necessary.

## 6. What a physical implementation must supply

The phase of the vertex advances by a radian over $1/D$ in the relative coordinate. For these numbers that is about $7.1\cdot10^{-51}$ in the chosen units. The coupling must support that momentum transfer while the incoming alternatives retain a coherent phase. Neither condition is derived from conservation. The centre position is localized and momentum is balanced in a preferred laboratory frame. The potential is a three-body multiplication operator of small finite range at equal time. The positive square-root kinetic operators are spatially nonlocal. There is no proof of microcausality, material fabrication, a relativistic interaction density, or a universal gravitational response of the switch.

A complete detector must also prepare the incoming alternatives, transport them through the field and account for the field and matter stresses before and after the read. A sealed storage device still faces the [conservation bound](Sealed.md). No large gravitational signal or new elementary interaction follows from the switch theorem. [Collision.py](Collision.py) checks the inequalities, samples the exact mass-shell map and checks the read algebra. The continuum bounds above are paper proofs.
