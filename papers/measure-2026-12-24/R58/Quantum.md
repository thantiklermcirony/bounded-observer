# A quantum writer without a preferred lattice origin

[First interaction](Gate/README.md) · [Retention](Retention/README.md) · [Second interaction](Use/README.md) · [Classical gravity](Gravity/README.md)

**Result.** Quantize all six real matter coordinates, including the clock and the two Cartesian coordinates of the marker. Evolve the full nonlinear lattice Hamiltonian. On the unit periodic mesh of spacing $h=1/N$ take the quantum action parameter $\eta=h^4$. There are normalized **pure states invariant under every cyclic shift** for which at area time $t=2.4$ the following two tests return the launch sign at **every site simultaneously**, with probability at least $1-O(h)$.

* Read positive if the memory $v>0$.
* Read positive if the later output $b>0.022$.

Otherwise read negative in each test. The result holds separately for both signs with the same Hamiltonian. The probability concerns commuting fields at one time. No successful clock history has been selected. The limit spends growing action in quantum units and concerns reduced matter. The cyclic constraint is exact on the mesh. Its relation to gravitational constraints is limited, as detailed in §7.

## 1. Classical data and action

Use area time $t$, $s=\ln t$, $0\le s\le S=\ln 3$, and unit spatial period. In the two-symmetry reduction the matter action is

```math
 \frac12\int ds\,dx\ \big[ Q_s^T G(Q)Q_s-e^{2s}Q_x^T G(Q)Q_x\big],
 \qquad Q=(U,r_1,r_2,v,w,b).
```

The conformal factor cancels from these classical matter equations. Proper time still depends on the fields through gravity. Fix the [Cartesian preparation](Gate/README.md) and [later turn](Use/README.md), with zero blank and angle $\pi/6$. The target metric is
$$
 G=\mathrm{diag}(H^2,1,1,1,F,1),\quad
 F=1+0.04 f(U)\chi(r)g(v),\qquad
 H=1+k(U)P_+(v)g_b(b).
$$
Here $P_+$ is the smooth selector called $S(v)$ in the turn. Both gates depend on dynamical variables. Choose the indicated bounded cutoffs with bounded derivatives through order three, including the radial cutoff that kills the angular function near the origin. We have $0.92\le F\le1.08$, $0.12\le H\le1.88$. Consequently $G$ and $A=G^{-1}$ are uniformly positive with bounded derivatives through order three on all of $\mathbb R^6$. Those bounds can be very large.

For clarity, at $t=1$ take $U=v=w=b=0$, $U_t=1$, $v_t=b_t=0$. The signal velocity is

```math
 w_t=L(x)+\sigma[L(x-1/2)-4L(4d(x,3/4))],\qquad
 L(z)=(1-25z^2)_+^4,
```

where the first two arguments use shortest periodic representatives, $d$ is circle distance, and the last $L$ is evaluated on the real line. The marker and its velocity at launch are obtained from
$$
 r^0(t,x)=a(t)(\cos 2\pi x,\sin 2\pi x),\quad
 a''+a'/t+4\pi^2 a=0,\quad a(1.25)=1/(2\pi),\quad a'(1.25)=0 .
$$
This formula specifies initial data. The marker subsequently reacts to the first coupling.

Write $Q^c,P^c=G(Q^c)Q^c_s$ for the classical solution and momentum density, with the sign understood. The classical inputs needed at $t=2.4$ are
$$
 \sigma v^c\ge 6\times10^{-7},\qquad
 b^c>0.0447\quad(\sigma=+1),\qquad |b^c|\le0.0002\quad(\sigma=-1)
 \tag{1}
$$
everywhere. The [positive kernel estimate](Retention/README.md) gives the first. For the second use the [turn and clock bounds](Use/README.md). On the active branch $U-U_f>0.11$ there, $`b=b_f+\tan\Theta\,(U-U_f)`$ with $b_f>-0.00025$ and $\tan\Theta\ge0.5$. On the inactive branch $b$ stays blank. All spatial derivatives of $Q^c$ through three and the first derivatives of $P^c$ are bounded on this finite slab. Indeed the classical estimates bound the first derivatives. In the characteristic equations for $Q_t^c\pm Q_x^c$, differentiate once and then twice in space. At each stage the highest derivatives occur linearly with bounded coefficients and the lower-order sources are bounded by the preceding stage. Integration on characteristics and Grönwall give the bounds since the connection has two bounded derivatives and the launch has the required regularity.

## 2. Regulator and state

Index sites modulo $N$, with $x_i=ih$, forward difference $D$, and bond midpoint average $m$. Write $`\langle z,z'\rangle_h=h\sum_i z_i^T z'_i`$ and use the same weights on bonds. In $L^2(\mathbb R^{6N},dQ)$ put

```math
 \widehat P_i=-\frac{i\eta}{h}\partial_{Q_i},\qquad
 \widehat{\mathcal H}_s=
 \frac h2\sum_i\widehat P_i^T A(Q_i)\widehat P_i
 +\frac{h t^2}2\sum_i(DQ)_i^TG((mQ)_i)(DQ)_i ,
 \qquad i\eta\,\Psi'=\widehat{\mathcal H}_s\Psi .
 \tag{2}
```

The imaginary unit in the momentum formula is distinct from the site index. This fixes the divergence ordering and the Lebesgue measure. Site amplitudes and momenta are untruncated. The form construction and differentiation details appear in §6.

Let $q_i(s)=Q^c(s,x_i)$ and $p_i(s)=P^c(s,x_i)$. Start with the unprojected normalized Gaussian
$$
 \Psi_0(Q)=(\pi\eta)^{-6N/4}
 \exp\left(-\frac{\sum_i|Q_i-q_i(0)|^2}{2\eta}
 +\frac{ih}{\eta}\sum_i p_i(0)^T(Q_i-q_i(0))\right).
$$
Each component has variances $\eta/2$ in position and $\eta/(2h^2)$ in momentum density. No Gaussian ansatz is made during propagation.

## 3. A mesh-independent error estimate

Denote the classical function in (2) by $\mathcal H_s$, with gradients in the cell inner product. Sampling the continuum solution gives

```math
 q'=\nabla_p\mathcal H_s(q,p),\qquad
 p'=-\nabla_q\mathcal H_s(q,p)+\rho,\qquad
 \|\rho\|_h\le C h.
 \tag{3}
```

Only the potential term has a spatial error. Its discrete force is $t^2$ times the backward divergence of $G(mq)Dq$ minus $t^2/2$ times the adjacent-bond average of $(Dq)^T(\partial G)(mq)Dq$. The bond flux agrees with its continuum midpoint value to $O(h^2)$ by Taylor's formula. Taking its divergence gives $O(h)$ error, as does the local gradient term. The same estimate holds across the periodic seam. Here and below $C$ in the tracking estimates can depend on the fixed couplings, launch and final time, independently of $N,\eta$ and sign.

Use deviations $r=Q-q$ (now the full displacement vector) and $u=\widehat P-p$. Define the relative form

```math
 \mathcal F_s=\widehat{\mathcal H}_s-\mathcal H_s(q,p)
 -\langle\nabla_q\mathcal H_s,r\rangle_h
 -\langle\nabla_p\mathcal H_s,u\rangle_h ,
```

where the gradients are at the sampled solution. Write $\mathbb E$ for quantum expectations, with squared norms understood as sums of quadratic forms. Put

```math
 X^2=\mathbb E\big(\|u\|_h^2+t^2\|Dr\|_h^2\big),\quad
 R^2=\mathbb E\|r\|_h^2,\qquad
 \mathcal E=\mathbb E\mathcal F_s+\Lambda R^2 .
```

For a sufficiently large fixed $\Lambda>0$ we have

```math
 c(X^2+R^2)\le \mathcal E\le C(X^2+R^2),\qquad
 \left|\mathbb E(\partial_s\mathcal F_s)_{r,u}\right|\le C(X^2+R^2).
 \tag{4}
```

The subscript denotes the explicit derivative in the translated representation, holding both deviations fixed. To verify these estimates consider one block with variables $(B,x,y,z,l)$ as follows.

| Block | $B$ | $x$ | $y$ | $z$ | $l$ |
|---|---|---|---|---|---|
| Site | $A$ | $q$ | $r$ | $p$ | $u$ |
| Bond | $G$ | $mq$ | $mr$ | $tDq$ | $tDr$ |

Before the weight $h$ its relative expectation is

```math
 \tfrac12\langle l\Psi,B(x+y)l\Psi\rangle+
 \mathrm{Re}\,\langle l\Psi,[B(x+y)-B(x)]z\Psi\rangle+
 \tfrac12\mathbb E\, z^T[B(x+y)-B(x)-DB(x)y]z .
```

This equality keeps both momentum factors outside the multiplier. No commutation of momentum through $A$ is used. The first term dominates $`c_0\|l\Psi\|^2`$. The other terms are bounded in magnitude by $`C(\|l\Psi\|\|y\Psi\|+\|y\Psi\|^2)`$. Here $x',z,z'$ are uniformly bounded. With deviations fixed, $l'=0$ at sites and $l'=l$ on bonds. The differentiated matrix remainder in the last term is bounded by $C|x'||y|^2$ using the third derivative. The whole differentiated block is bounded by $`C(\|l\Psi\|^2+\|y\Psi\|^2)`$. Sum, use $`\|mr\|_h\le\|r\|_h`$, absorb the cross term by Young's inequality, and choose $\Lambda$ to obtain (4).

The exact identities are

```math
 (\mathbb E\mathcal F_s)'=
 \mathbb E(\partial_s\mathcal F_s)_{r,u}
 -\mathrm{Re}\,\langle\rho,\mathbb E V\rangle_h,\qquad
 (R^2)'=2\mathrm{Re}\,\mathbb E\langle r,V\rangle_h,\quad
 V_i=A(Q_i)\widehat P_i-A(q_i)p_i .
 \tag{5}
```

The last pairing has $r\Psi$ on the left and $V\Psi$ on the right. These follow from the energy and first-moment identities proved in §6. In particular, writing $g=\nabla\mathcal H_s(q,p)$ and $J(q,p)=(p,-q)$, the center velocity is $Jg+(0,\rho)$. Differentiating the tangent subtraction, the term $`-g\cdot J\mathbb E\nabla\widehat{\mathcal H}_s`$ equals $`(Jg)\cdot\mathbb E\nabla\widehat{\mathcal H}_s`$. The derivative at fixed deviations uses the full center velocity instead of $Jg$. Their difference is precisely the residual term in (5), using real symmetrized first moments.

Since $`(\mathbb E\|V\|_h^2)^{1/2}\le C(X+R)`$, (3)–(5) imply $\mathcal E'\le C\mathcal E+Ch^2$. At launch $R^2=3\eta$ and $X^2=9\eta/h^2$ from the six independent components and each bond difference. Integration yields
$$
 \boxed{\displaystyle \sup_{0\le s\le S}(X^2+R^2)
 \le C(h^2+\eta/h^2).}
 \tag{6}
$$
These are errors relative to one translated center for the **unprojected** state. A translation-invariant superposition need not be close to one such center.

## 4. One joint success event

For any vector of site values $r$, pick a site with $`|r_i|\le\|r\|_h`$. The path to any other site has length at most one. Summing differences and applying Cauchy–Schwarz gives

```math
 \max_i |r_i|^2\le 2\|r\|_h^2+2\|Dr\|_h^2.
```

This inequality applies to the commuting position variables in the position representation. By (1), if the maximum position error is less than $d_0=5\times10^{-7}$, every memory sign and output threshold decision is correct. In fact the output also tolerates an additional absolute calibration error $0.020$ under this condition. Denote by $B_\sigma$ the position projection for **any** wrong decision at $t=2.4$. From (6)

```math
 \|B_\sigma\Psi(\ln 2.4)\|^2
 \le 2C d_0^{-2}(h^2+\eta/h^2)=O(h^2)\quad(\eta=h^4).
 \tag{7}
```

This argument avoids a sum of probabilities over $N$ sites. The small threshold and the unoptimized constants prevent a practical estimate of a sufficient $N$.

## 5. Remove the lattice origin coherently

Let $T$ cyclically shift all coordinates by one site and put

```math
 W_0=\sum_{j=0}^{N-1}T^j\Psi_0,\qquad
 \Phi_0=W_0/\|W_0\| .
```

The sum divided by $N$ is the orthogonal projector onto the invariant subspace applied to $\Psi_0$. Gaussian integration gives
$$
 |\langle\Psi_0,T^j\Psi_0\rangle|
 =\exp\left[-\frac{\sum_i (|\delta q_i|^2+h^2|\delta p_i|^2)}{4\eta}\right],
$$
where the deltas are the differences of the respective centers at launch. The two Cartesian marker coordinates alone contribute

```math
 4N\sin^2(\pi j/N)\,[a(1)^2+h^2 a'(1)^2]
```

to the numerator. At launch their momentum is exactly $r_t^0$, since $t=1$ and their metric block is the identity. The equation for $a$ gives
$$
 (a'^2+4\pi^2a^2)'=-2a'^2/t,\qquad
 a'(1)^2+4\pi^2a(1)^2\ge1 .
$$
For $N\ge7$ the bracket is at least $h^2$, even if the marker radius vanishes at launch. For nonzero shifts $\sin(\pi j/N)\ge 2/N$. Hence every off-diagonal overlap is bounded by $\exp(-4h^3/\eta)$, and

```math
 \left|\frac{\|W_0\|^2}{N}-1\right|
 \le (N-1)e^{-4/h}=o(1)\qquad(\eta=h^4).
```

Both (2) and the event $B_\sigma$ commute with $T$. The triangle inequality, allowing arbitrary interference in the failure sector, now gives

```math
 \boxed{\displaystyle
 \|B_\sigma\Phi(\ln 2.4)\|^2
 \le \frac{N}{1-(N-1)e^{-4/h}}\,
       \|B_\sigma\Psi(\ln 2.4)\|^2=O(h).}
```

No orthogonality after a partial measurement is assumed. This is a coherent superposition, with no random classical choice of origin. It specifies an allowed initial vector. If prepared by projecting the original packet and keeping only success, that preparation step would have probability $`\|W_0\|^2/N^2\sim1/N`$.

## 6. Operator domains and differentiation

Here $N,\eta>0$ are fixed. Constants in this section may depend on both. We give the construction to handle the unbounded fields and the free uniform modes.

Write (2) as $K+t^2 V_0$, with kinetic form $K$ and nonnegative multiplication potential $V_0$. On the intersection of $H^1$ with $\sqrt{V_0}\Psi\in L^2$ the forms are closed, dense and uniformly equivalent after adding the squared norm, by ellipticity and $1\le t\le3$. Use their positive self-adjoint representatives. Smooth compactly supported functions form a form core by truncation and mollification. The common **operator** domain is
$$
 \mathcal D=D(K)\cap D(V_0).
$$
Indeed $|\nabla V_0|\le C(\sqrt{V_0}+V_0)$ by the bond formula. If $f=(K+t^2V_0)\psi$ in the form sense, test against $V_M\psi$ with $V_M=V_0/(1+V_0/M)$. This bounded Lipschitz multiplier obeys the same gradient bound with $V_M$ in place of $V_0$, uniformly in $M$. The kinetic term has real part bounded below by
$$
 c\int V_M|\nabla\psi|^2-C\int(1+V_M)|\psi|^2
$$
by ellipticity and Young's inequality on the derivative of the multiplier. The potential term dominates $`\|V_M\psi\|^2`$. Thus

```math
 \|V_M\psi\|^2\le \|f\|\|V_M\psi\|+C(\|\psi\|^2+\|f\|\|\psi\|).
```

Monotone convergence gives $V_0\psi\in L^2$. Subtracting its contribution in the weak equation, first on the form core, gives $K\psi\in L^2$. The converse follows by testing directly. This also proves uniform equivalence of the graph norms. Gaussian data belong to $\mathcal D$ by explicit differentiation.

For completeness, freeze the Hamiltonian at the left endpoints of partitions of the time interval. Each unitary step preserves the frozen graph norm $`\|\psi\|+\|\widehat{\mathcal H}_s\psi\|`$. A change of freezing time by $\Delta$ costs a factor at most $1+C|\Delta|$ because $V_0$ is graph bounded. The approximate paths thus stay bounded in $\mathcal D$. Variation of constants between two partitions bounds their uniform $L^2$ difference by a constant times the sum of the two mesh widths, since the difference of their generators is a scalar of that order times $V_0$. They converge to an $L^2$-Lipschitz path, weakly in $\mathcal D$ at each time by boundedness and uniqueness of the $L^2$ limit. Passing to the integrated equation against any fixed test vector gives the Schrödinger equation strongly almost everywhere. The path is weakly continuous in $\mathcal D$ by the same boundedness argument. Norm conservation gives uniqueness. Backward evolution gives the inverse, and density extends the propagator unitarily. In particular the Hamiltonian image is weakly continuous. The path is continuous in the form norm since the squared form norm of a difference is bounded by its $L^2$ norm times a uniform graph bound.

The energy expectation is locally Lipschitz. In its difference quotient, vary the vector in the left slot with the new Hamiltonian and new right vector, and in the right slot with the old Hamiltonian and old left vector. The remaining coefficient change is the explicit time difference between the two vectors. Strong differentiability almost everywhere and weak continuity of the Hamiltonian image give cancellation of the two vector terms by the Schrödinger equation. This leaves $`\mathbb E\partial_s\widehat{\mathcal H}_s`$.

For first moments test the integrated commutator identity with bounded translations $\psi(Q)\mapsto\psi(Q+\lambda e)$ and multipliers $\exp(i\lambda\langle e,Q\rangle_h/\eta)$ for any real array $e$. They preserve the form domain and converge strongly there to the identity, first on the form core and then by density. Conjugation shifts the positions or momenta by constants. The divided differences of the shifted forms are bounded by a constant times the form norm squared for $|\lambda|\le1$, by the bounded coefficient derivatives and the linear bond differences. Differentiating at zero therefore gives the canonical first moments

```math
 (\mathbb E Q)'=\mathrm{Re}\,\mathbb E(A(Q)\widehat P),\qquad
 (\mathbb E\widehat P)'=-\mathbb E\nabla_Q\widehat{\mathcal H}_s.
```

The last derivative differentiates the coefficients and bond factors as forms. For the position moments needed here, first test with bounded multipliers $`L_M=\|Q\|_h^2/(1+\|Q\|_h^2/M)`$. Their cell gradient is bounded by $2\sqrt{L_M}$. The kinetic product rule bounds the growth of $\sqrt{\mathbb E L_M}$ by the root mean square of the ordered velocity $A(Q)\widehat P$, bounded on this interval at fixed regulator. Monotone convergence supplies the full position second moment, including uniform modes. The same truncations centered on $q(s)$ then give the second identity in (5) by dominated convergence in the integrated equation, with the velocity corrected by $q'$. This justifies the tangent calculation without assigning a lower bound to a moving-frame Hamiltonian with a linear potential.

## 7. Which constraint has been imposed?

The state, dynamics and joint decision respect the exact finite symmetry $C_N$. The same answer is available at any site with at least the joint reliability, although naming a particular coordinate site is not itself invariant. For example the average of the site success projectors gives an invariant probability operator. No absolute lattice origin is needed for the decision.

The classical launches have zero total spatial momentum. The lattice projection removes nontrivial characters of the cyclic shift group. It does **not** impose an infinitesimal continuum momentum operator, all local diffeomorphism constraints, or a quantum Einstein constraint algebra. The area time and symmetry reduction were chosen classically. The metric is not a quantum degree of freedom in (2). Nor does nearest-neighbor coupling establish an exact relativistic light cone on this finite mesh.

Finally, $\eta=h^4$ amounts to increasing the overall action in quantum units as the mesh is refined, keeping the classical couplings fixed. Even at launch the unprojected momentum and bond fluctuations here cost $9\eta/h^2$. This proof does not produce an interacting continuum theory at fixed action. It shows that nonlinear writing, later control and removal of the lattice origin are compatible in one explicit quantum limit.
