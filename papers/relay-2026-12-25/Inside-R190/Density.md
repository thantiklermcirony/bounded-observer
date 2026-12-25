# How closely a positive clock can copy the density experiment

**Daniel John Murray · The Bounded Observer · R190 · Half-line result**

[Guide](README.md) · [Exact sufficient bounds](density.py)

The density experiment uses a moving head to read a memory. R189 separated its predictions from those of positive clocks at a specified internal energy. Here we keep the entire applied load, the offered packet, the acceptance window and the reflecting contact fixed. We vary **the internal energy available above the clock floor**.

* To reproduce the high probability that the offered packet enters the joint window, any positive clock in this class needs more than **1.22879** extra units. An explicit positive clock succeeds with **1.25**. In a limit of narrower windows and longer packets the threshold tends to exactly 1.25.
* At the latter allowance, three positive clocks reproduce the large memory response to within the errors below. All give a flip probability above **0.960** on the accepted input. At the base allowance the R189 upper bound is **0.875**.
* Allow larger budgets and there is a sequence of **local fourth-order** clocks whose accepted inputs, scan probabilities and reflected flux amplitudes converge to those of the given density problem. This includes the actual hard spectral window. A proof for time evolution alone would not settle that statement.

| Positive clock at extra allowance 1.25 | Bare scan probability at every setting lies between | Absolute difference from density flip probability below |
|---|---:|---:|
| Spectral clipping | 0.199996 and 0.200001 | 0.000068 |
| Local shifted Laplacian | 0.199985 and 0.200001 | 0.000135 |
| Local even fourth-order law | 0.199964 and 0.200002 | 0.000260 |

The test can **infer a required allowance** from successful preparation. Establishing that nature supplies less than that requires independent information. The numbers refer to a model in specified units. There is no laboratory data set here.

## 1. What stays fixed

On $x>0$ write $p=-i\partial_x$ formally. Use the Dirichlet Laplacian $p^2=-\partial_x^2$ and $T=p^2/(2k)$, with $k=2^{60}$, $a=k+2$, $c=k+6$, $T_j=j^2/(2k)$ for $j=a,c$. Define

```math
 m_0=T_a-1/2,\qquad m_1=T_c-2,\qquad
 E=m_1+3/4,\qquad B_*=T_c=E+5/4,\qquad
 \Delta=T_c-T_a=4+16/k.
```

Let $L=2^{22}$ and let $\tau=x$ through $L+1$. On the next unit interval set $\tau'=1-3s^2+2s^3$ where $s=x-L-1$, then continue constantly with matching values. For $U=e^{4i\tau}$ use the matter operators

```math
 F=\frac15\begin{pmatrix}4&2U\\2U^\dagger&1\end{pmatrix},
 \quad Q=I-F,\quad
 M_t=\begin{pmatrix}m_0&U\\U^\dagger&m_1\end{pmatrix}+tQ
     =\mathrm{diag}(T_a,T_c)+(t-5/2)Q .
```

The density operator is $G_t=M_t-T$. A positive clock has $G_t=M_t+h-B$, with $h\ge0$ acting identically on both matter labels and all setting values. $B$ is its internal allowance. Tensor identities are suppressed. For the bare scan take $t=j/128$, $0\le j\le63$. For the controlled experiment take a selector bit, $t=|1\rangle\langle1|/2$, and denote the resulting operator by $G$. Let $S=|+\rangle\langle+|$ for $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$.

Put $g=\sqrt{8/(3L)}\sin^2(\pi(x-1)/L)$ on $[1,L+1]$ and zero outside. Let $w=g e^{-icx}$. Define orthonormal packets

$$
 \Psi=(2Uw,w)/\sqrt5,\qquad \Xi=(-Uw,2w)/\sqrt5 .
$$

Here $F\Psi=\Psi$ and $Q\Xi=\Xi$. In the bare scan the launch is $v=(0,w)=(\Psi+2\Xi)/\sqrt5$. For the selector offer $\Phi=|+\rangle\Psi$. The acceptance rule is the window $\Pi=\mathbf1_{[-\epsilon,\epsilon]}(G)$, $\epsilon=1/4096$. Write $`p_{\rm in}=\|\Pi\Phi\|^2`$ and $u=\Pi\Phi/\sqrt{p_{\rm in}}$ on success. The detector uses this internal amplitude and a blank memory. In the scan the window is applied directly to $v$ using $G_t$, with no selection of a spectral branch.

This specifies a common **rule**. The projection and the correlation of head momentum with internal energy are determined by the actual operator. The raw offered packet is identical. We have not supplied a device that implements the rule without already knowing the operator. A source of the offered phase and its energy also requires physical justification.

## 2. Necessary allowance from the success rate alone

Suppose a positive comparison succeeds with $`p_{\rm in}=p_*>0`$. Write its normalized accepted state as $u=(y,z)$ in the matter basis, including the selector and any hidden clock components. Put $`q=\|Qu\|`$, $\delta=B-E$. Since $`|\langle\Phi,u\rangle|=\sqrt{p_*}`$ and $Q\Phi=0$, $`q\le\sqrt{1-p_*}`$. The decomposition $F u=(2U f,f)/\sqrt5$ and the corresponding orthogonal decomposition on $Q$ imply

```math
 \|z\|\ge\frac{\sqrt{p_*}-2q}{\sqrt5},\qquad
 \|U^\dagger y-2z\|=\sqrt5\,q .
```

The lower matter row of $G u$ equals

$$
 (h+5/4-\delta)z+(1-2t/5)(U^\dagger y-2z).
$$

Take its real inner product with $z$. Positivity of $h$, the contraction $1-2t/5$, and $`\|Gu\|\le\epsilon`$ give $`(5/4-\delta)\|z\|\le\epsilon+\sqrt5\,q`$ when $z\ne0$. Therefore for $`\sqrt{p_*}>2\sqrt{1-p_*}`$,

```math
 \boxed{\quad \delta\ge\frac54-
 \frac{\sqrt5\,\epsilon+5\sqrt{1-p_*}}{\sqrt{p_*}-2\sqrt{1-p_*}}.\quad} \tag{1}
```

The density success guarantee below is $`p_*\ge1-(4096\cdot10^{-6})^2=0.999983222784`$. Substitution forces $\delta>1.22879$. This conclusion uses a measured or stipulated **preparation success fraction**, including failures. Observing a large conditional flip probability alone does not supply it.

## 3. Three constructions with the same allowance

First set $`B=B_*`$. The following excess operators all act on the same factor as $T$.

1. **Spectral clipping.** $`h=(B_*-T)_+`$ is bounded, positive and generally nonlocal. Its shifted kinetic operator is $`-\min(T,B_*)`$. On each carrier packet $w_j=g e^{-ijx}$, $j=a,c$, the scalar contraction $`|\min(s,B_*)-T_j|\le|s-T_j|`$ for $s\ge0$ bounds its error.
2. **Local shifted Laplacian.** $h=(\Delta/16)e^{-icx}p^2 e^{icx}$. This is positive by unitary conjugation with the transported Dirichlet domain. Its formal symbol is $(\Delta/16)(p+c)^2$. The signed shift is allowed here. It changes the kinetic law relative to the fixed load.
3. **Local even law.** $h=(T-T_c)^2/\Delta$ on $`\mathrm{dom}\,T^2`$. This uses the square of the same self-adjoint Laplacian, with the additional boundary condition belonging to that square. The differential expression is even in momentum.

All three clocks have infimum zero and central kinetic values $h_a=\Delta$, $h_c=0$. These are values on the interior carriers, which are not normalizable plane-wave eigenfunctions on the half-line.

For the density operator and the clipped clock the error on each carrier is bounded by

```math
 \|(T-T_j)w_j\|\le(c/k)\|g'\|+\|g''\|/(2k)<r_0=10^{-6},
```

using $`\|g'\|=2\pi/(\sqrt3 L)`$ and $`\|g''\|=4\pi^2/(\sqrt3 L^2)`$. Both the value and first derivative vanish at each join. For the shifted Laplacian the error is at most $`(\Delta/16)(8\|g'\|+\|g''\|)<2r_0`$. These componentwise inequalities give

```math
 \|G_t\Psi\|\le r,\qquad \|(G_t+5/2-t)\Xi\|\le r,\qquad \|G\Phi\|\le r
```

with $r=r_0$ for density and clipping, $2r_0$ for the shifted law. The middle inequality uses scalar $t$. All energy differences are taken before numerical evaluation.

### The fourth-order domain matters

The offered envelope need not be in $`\mathrm{dom}\,T^2`$. To estimate the spectral weights, use the following auxiliary vectors **only in the proof**. In each component put $Y_j=T-T_j$ and multiply by $A_j=(1+Y_j^2/9)^{-1}$. The new vectors are in $`\mathrm{dom}\,T^2`$. On $w_j$,

```math
 \|(I-A_j)w_j\|\le r_0/6,\quad
 \|Y_j A_j w_j\|\le r_0,\quad
 \|Y_j^2 A_j w_j\|\le(3/2)r_0 .
```

Indeed $|s|/(9+s^2)\le1/6$. The fourth-order kinetic error on these vectors is at most $(2+3/(2\Delta))r_0$ by expansion about $T_j$. The load part $(t-5/2)Q$ or its translate for $\Xi$ contributes at most $5r_0/12$ because the original packets have the exact respective matter polarizations. This gives residual below $2.8r_0$ for each auxiliary vector.

For all four models the following bounds apply to the **original** packets. Use $r=3.2r_0$ for the fourth-order model.

```math
 \|(I-\Pi)\Phi\|\le r/\epsilon,\qquad
 \|G\Pi\Phi\|\le r,\qquad
 \|(I-\Pi_t)\Psi\|\le r/\epsilon,\qquad
 \|\Pi_t\Xi\|\le r/(2-\epsilon).
 \tag{2}
```

Here $\Pi_t$ uses $G_t$. For vectors in the operator domain these follow by spectral integration. To restore the original fourth-order inputs, add $r_0/6$ to each projection norm estimate and $\epsilon r_0/6$ to the bound for $G\Pi\Phi$. The displayed constants cover these additions.

It follows that $p_{\rm in}\ge1-(r/\epsilon)^2$. For $s=r/\epsilon$ and $b=r/(2-\epsilon)$ the scan obeys

```math
 \frac{1-s^2-4b}{5}\le\|\Pi_t v\|^2\le \frac{1+4b+4b^2}{5}.
```

Thus clipping achieves the same guaranteed success threshold as the density case. In a family with $L\to\infty$, $k$ growing faster than $L^2$, $\epsilon\to0$ and $\epsilon L\to\infty$, the packet error divided by the window width tends to zero. The pressure inequalities remain valid since derivatives of the switched load are bounded independently of $L$. Apply (1) to the required success $1-(r/\epsilon)^2$. The infimum extra allowance for that requirement tends to exactly $5/4$, with clipping supplying the upper bound. This is a family of conditional experiments.

## 4. A direct estimate of the reflected record

Use the same read head on $y\ge0$ with total operator $G-\partial_y^2$ and Robin contact

$$
 \partial_y\psi(0)=\mathcal L\psi(0),\qquad
 \mathcal L=\ell_0 I+(\ell_1-\ell_0)D,\quad
 D=S\otimes(I-X_{\rm mem})/2,\quad
 \ell_0=16/5,\quad \ell_1=320 .
$$

$X_{\rm mem}$ flips the memory. Without the bounded selector load the internal operator strongly commutes with the Robin operator because they act on different factors. Take their self-adjoint sum by joint spectral calculus and restore the bounded load. This also defines the total operator for the unbounded negative kinetic law.

At total energy $\kappa^2$ after the allowance subtraction, $32\le\kappa\le34$, put

```math
 K=(\kappa^2-G)^{1/2},\quad J=(\mathrm{Re}\,K/\kappa)^{1/2},\qquad
 (\mathcal L-iK)v_{\rm out}=-(\mathcal L+iK)u .
```

Choose the positive imaginary square root on closed channels. These equations give the incoming and reflected waves $e^{-iKy}u+e^{iKy}v_{\rm out}$ in the weak spectral sense. The incoming amplitude includes the blank memory. The real part of $\mathcal L-iK$ and its adjoint is at least $\ell_0$. Closed range and trivial adjoint kernel give invertibility. Imaginary parts of the boundary form give $`\|Jv_{\rm out}\|=\|Ju\|`$. The squared memory-one component of $`Jv_{\rm out}/\|Ju\|`$ is the flip probability. This counts all outgoing flux, allowing every energy transfer and retaining the closed modes in the boundary equation.

Set $s=r/\epsilon$, $`g_*=r/(1-s^2)`$ and $`q_*=s/(1-s^2)`$. From (2), $`\|Gu\|\le g_*`$ and $`\|Qu\|\le q_*`$ since $Q\Phi=0$. Also $\langle S\rangle_u\ge1-s^2$ by overlap with $\Phi$. The constant-speed comparison

$$
 v_0=[r_0' I+(r_1'-r_0')D]u,\qquad
 r_j'=-(\ell_j+i\kappa)/(\ell_j-i\kappa)
$$

has unit norm. Its squared memory-one component equals $d^2\langle S\rangle_u$, where

$$
 d^2=\frac{1}{1+((\kappa+1024/\kappa)/(1584/5))^2}.
$$

The key improvement over a worst-case detector error is $`\|[G,D]u\|\le\|Qu\|/4`$. Only the selector load contributes. Thus $`\|Gv_0\|\le g_*+q_*/2`$. Factor the scalar squares on open channels and use $|K(z)-\kappa|=\sqrt z$ on closed ones to get

$$
 |K(z)-\kappa|\le |z|/\kappa,\qquad |J(z)-1|\le |z|/\kappa^2 .
$$

Then $e=v_{\rm out}-v_0$ obeys $`\|(\mathcal L-iK)e\|\le R=(2g_*+q_*/2)/\kappa`$. Its real and imaginary quadratic forms bound $`\|e\|\le R/\ell_0`$ and $`\|Je\|^2\le R\|e\|/\kappa`$. Consequently

```math
 \|Jv_{\rm out}-v_0\|\le
 H=\frac{2g_*+q_*/2}{320}+\frac{g_*+q_*/2}{1024},
 \qquad |\|Ju\|-1|\le j_*=g_*/1024 .
```

We used $\sqrt{\kappa\ell_0}>10$. The normalized flux vector is within $`(H+j_*)/(1-j_*)`$ of $v_0$. For two unit vectors the difference of any projected squared norms is at most twice their distance. Hence

```math
 |P_{\rm flip}-d^2|\le s^2+\frac{2(H+j_*)}{1-j_*}.
```

The right side is below 34, 101 and 226 parts per million respectively for $r/r_0=1,2,3.2$. The comparison in the opening table adds the two individual errors relative to the same $d^2$. These are conditional records on accepted launches. The acceptance fraction is bounded separately in section 3. A combined success-and-flip probability differs from the conditional one by at most $s^2$.

## 5. Arbitrarily accurate approximation at increasing allowance

The preceding margins are sufficient estimates. To go beyond any fixed tolerance while keeping **this packet, these loads and this wall**, take $B\to\infty$ and

$$
 h_B=\frac{(T-2B)^2}{4B},\qquad
 G_B=M+h_B-B=M-T+\frac{T^2}{4B}.
$$

Use either a fixed scalar load or the controlled one. This clock is positive, local, independent of the setting and even in momentum. It has spectral infimum zero. Its quartic dispersion introduces additional channels. It is important to include those in the actual reflection equation.

**Window convergence.** $G_B$ is self-adjoint on $`\mathrm{dom}\,T^2`$ and converges on that domain to $G=M-T$. This domain is a core for $G$ by truncating the spectral measure of $T$ and using boundedness of $M$. For $f=(G-i)\xi$ on this dense image,

```math
 \|(G_B-i)^{-1}f-\xi\|\le\|(G-G_B)\xi\|\to0.
```

The same holds at $-i$. This proves strong resolvent convergence. Products and uniform approximation by the algebra of the two resolvents give strong convergence for continuous functions vanishing at infinity. Bounded continuous functions follow by cutoff, using the strong convergence of compact cutoffs and a fixed input to bound the tails.

Hard windows additionally require absence of endpoint atoms in the limit. For an eigenvector of $G$ at $z=\pm\epsilon$, use the domain-preserving unitary dilation $V_s f(x)=e^{s/2}f(e^s x)$. Divide the expectation of $[G,V_s]$ by $s$ and take $s\to0$. The bounded logarithmic derivative of $M$ and strong continuity give

$$
 0=\langle 2T+xM'\rangle=\langle2(M-z)+xM'\rangle .
$$

But $M\ge kI/2$ and $`\|xM'\|\le4(L+2)`$, so $k-2\epsilon-4(L+2)>0$ rules this out. The derivative bound follows from the off-diagonal coefficient $(1-2t/5)U$ and $|\tau'|\le1$. Approximation of the indicator by continuous upper and lower ramps therefore gives strong convergence of the projections. The mass of the shrinking endpoint neighborhoods tends to zero on each fixed input. This proves convergence of the bare scan and of the normalized accepted launch since the limiting success is positive. It avoids assuming that the original envelope belongs to the fourth-order domain.

**Stationary flux convergence.** Write $\ell=(\ell_0+\ell_1)/2$, $A=\mathcal L-\ell I$ and $R_B=(\ell-iK_B)^{-1}$, using $K_B,J_B$ formed from $G_B$. Then

$$
 J_B v_{{\rm out},B}
 =-J_B R_B(I+A R_B)^{-1}(\mathcal L+iK_B)u_B .
$$

The spectral multipliers $R_B$ and $J_B R_B$ use bounded continuous scalar functions of energy, including at threshold. Both decay at either infinity, uniformly on the given compact $\kappa$ interval. Thus they converge strongly, uniformly in $\kappa$ on each fixed input by a finite sup-norm net of the scalar functions. The same follows for $K_B u_B$ and $J_B u_B$ by inserting a continuous cutoff equal to one on the common incident window. The possibly noncommuting middle inverse has a uniformly convergent Neumann series since

```math
 \|A R_B\|\le\frac{\ell_1-\ell_0}{\ell_1+\ell_0}=\frac{99}{101}<1 .
```

Products converge uniformly on fixed vectors by uniform norm bounds and compactness of each limiting vector path in $\kappa$. Hence normalized outgoing **flux vectors** converge uniformly over the band, since the incoming flux norms stay away from zero. In particular the memory probabilities converge. No small-error expansion of the wall or deletion of the extra channels is needed.

This conclusion is stronger than convergence of a selected mean and weaker than operator-norm agreement on arbitrary high-energy inputs. It applies to the fixed, finite collection of settings and the incident preparation rule here. It gives no uniform rate for arbitrary clocks, no approximation of an exact zero-width atom, and no theorem on asymptotic completeness of an arbitrary moving packet. Growing $B$ is a physical resource. None of these copies satisfies an independently verified base allowance.

## 6. The common offset and the physical question

The very large $k/2$ offset can be cancelled algebraically. On the Dirichlet domain conjugate the density operator by multiplication of the state by $e^{-ikx}$, that is, take $e^{ikx}G e^{-ikx}$. The expression becomes

$$
 M-k/2+p-p^2/(2k).
$$

Only the combined differential operator is used. Momentum alone has no self-adjoint realization generating translations on this half-line. In this representation the two carrier frequencies have magnitudes 2 and 6. The comparison offset is also finite after subtracting $k/2$ from both $M$ and $B$. This removes a severe numerical cancellation. It does not certify that an experimental preparation shares the same energy reference.

The absolute floor and the loading law enter the physical interpretation. The contact by itself cannot determine them. A test would need independent calibration of the offered packet, the response of the source and the allowed pre-contact energy. Positivity here concerns ordinary Hamiltonians. It does not require their classical matter or stress to solve the same gravitational field equations as the density hypothesis.
