# A smooth rotor turns a phase into an orientation, if it can wait

**Daniel John Murray · The Bounded Observer · R239 · Analytical research note**

[Guide](README.md) · [Independent calculations](control.py) · [Transcript](control.txt)

Two waves carry signs. Can one material device show whether they agree without borrowing a handedness convention? In R238 the final comparison exchanged whole rotor states. Here a single group rotor does the splitting and recombination by its own kinetic energy. At the end, **look at an ordinary direction cosine**. The target metric is fixed, local and positive. The wave fields and apparatus have a common classical light cone.

There is a price. With $\epsilon=\hbar/V=1/N$, good readout occurs near $u=2\pi N$ in logarithmic area time. At fixed $b=1$ this means area $t=\exp(2\pi N)$ in the chosen units. A fixed fractional uncertainty in the rate can wash the result out. This construction changes the instruments and deadline in R238. It gives a dynamical route from an initially unsplit state to a coarse coordinate record in the reduced model. It leaves spatial collection and a stable local memory open.

## 1 · One action and one ordering

Use the R238 area reduction, two independent copies of the neutral array pair, and one homogeneous rotor $Q\in SO(3)$. In each copy the first array has angular momentum $\ell_j=\epsilon m_j$ with $m_j=\pm1$ and the second has the opposite momentum. The axial mode number is $N$ in both copies. The clock coordinate is $\chi$. Write $Q^{-1}dQ=\sum_i A_i\theta_i$ with $A_i$ the generators of right-handed rotations about the coordinate axes. Take the wave-map target

```math
 h=d\chi^2+\tfrac12\theta_x^2+\theta_y^2+\theta_z^2+
 \sum_{j=1}^2\bigl(|dX_j-g(\chi)JX_j\theta_z|^2+|dY_j|^2\bigr).
```

Here $J$ rotates the first array index. Use $g=(2\pi/3)\sin^4(\pi\chi)$ on $[0,1]$, zero outside, and $`G(\chi)=\int_{-\infty}^{\chi}g(r)\,dr`$. Then $G(+\infty)=\pi/4$. This profile is $C^3$. A smooth compactly supported profile of the same integral gives the same proof with different constants. The noncommuting axes and their unequal inertias are explicit material inputs.

Couple $\tfrac12 g^{ab}h_{AB}\partial_a\phi^A\partial_b\phi^B$ to Einstein gravity. The triangular change of coframe gives a positive metric with volume proportional to Haar measure times coordinate volume. Multiplying the field equations by the inverse target metric leaves the metric wave operator as principal part. For the axial ansatz $X_j=x_j\otimes(\cos Nz,\sin Nz)$ and similarly for $Y_j$, the temporal and axial derivatives still contract to zero. The transverse sources of the trace-reversed equations vanish. The homogeneous rotor only receives homogeneous source terms. Thus the same classical reduction applies.

Fix conventions carefully. For $`R_i f(Q)=\partial_\alpha f(Qe^{\alpha A_i})|_0`$, use dimensionless $J_i=iR_i$ with $[J_x,J_y]=iJ_z$. Put $L_i=\epsilon J_i$. The canonical momentum along $R_i$ is $-L_i$. The horizontal field along $z$ is $R_z+g\sum_j JX_j\cdot\partial_{X_j}$. It and the other frame fields have zero divergence. The negative Laplace–Beltrami ordering gives the exact reduced expression on each charge sector

```math
 \begin{aligned}
 k&=m_1+m_2,\quad P=-i\epsilon\partial_\chi,\\
 A_k&=\tfrac12P^2+\tfrac12\mathbf L^2+\tfrac12L_x^2
          -\epsilon k g L_z+\tfrac12\epsilon^2 k^2g^2,\\
 H_b(t)&=\frac b{4t}+\frac{h_{w,1}(t)+h_{w,2}(t)}b+\frac{A_k}{bt},
 \qquad u=\frac{\log t}{b}.
 \end{aligned}
```

The square before expansion contains $(L_z-\epsilon k g)^2$. The wave energies $h_{w,j}$ are the two isotropic oscillators in each copy and commute with $A_k$. Start at $t=1$. The rotor and clock propagate by $\exp(-iuA_k/\epsilon)$ on the positive $b$ fibers. In a fixed spin sector the interaction is a bounded matrix potential on the line. The clock experiences its force. No external time switch appears.

## 2 · A visible and reflection-invariant readout

Take the integer spin $N$ sector in functions of $Q$. For alignment $a=\pm1$ use normalized rotation matrix elements $`\sqrt{2N+1}\,D^N_{aN,j}(Q)`$, denoted $|j\rangle_a$, $-N\le j\le N$. The left label is conserved. The right label has $L_z=j/N$. Write $|s\rangle$ for the two poles $j=sN$ in the chosen sector. At $u=0$ start at the single pole $s=a$. Mix the two alignments equally, independently of the waves. No phase superposition of opposite poles is supplied.

Set $q=Q_{zz}$ and use the two multiplication effects $(1\pm q)/2$. The plus outcome reports agreement. These effects are fixed smooth functions of the field value. Simultaneously conjugating $Q$ by a half-turn about $x$ and reflecting the first indices of the arrays preserves the metric, swaps alignments and signs, and preserves $q$. The device has an internal axis and a shared coupling to both signs. Independent reversals are outside that symmetry.

On the fixed left label the expectation is exactly

```math
 \langle q\rangle=\frac{a}{N+1}\langle J_z\rangle .
```

Indeed the right $z$ rotations eliminate cross terms between distinct $j$. In the symmetric product of $2N$ spin halves the squared highest or lowest row element is $\binom{2N}{N+j}p^{N+j}(1-p)^{N-j}$, $p=(1+a q)/2$, by expanding the product. Haar measure gives uniform $p$ on $[0,1]$. The normalized mean of $p$ is $(N+j+1)/(2N+2)$, giving the identity. The spin halves are a representation calculation. The rotor itself has integer labels. The formula holds after tracing over the clock as well.

## 3 · Free splitting and recombination

The Casimir is constant here. Remove that phase and put

```math
 T(v)=\exp[-iv J_x^2/(2N)],\qquad U=T(\pi N)
 =\tfrac{1-i}{2} I+\tfrac{1+i}{2}e^{-i\pi J_x}.
```

The last equality follows from even and odd integer squares modulo four. The half-turn swaps the poles with phase $(-1)^N$. Hence $U$ creates equal amplitudes from either pole. The operation follows from the local differential kinetic term acting for a long time. This use of one-axis twisting is established spin physics. See [Gessner, Smerzi and Pezzè, supplemental discussion of twisting](https://arxiv.org/pdf/1811.12443) and [fractional revivals in a collective spin model](https://arxiv.org/abs/1404.4296).

At the midpoint allow the two poles to acquire $e^{isk\pi/4}$. Denote that diagonal operation on the poles by $D_k$. For $k=0$, $U D_k U$ is the half-turn. For $k=\pm2$, $D_k$ is proportional to the pole sign and anticommutes with the half-turn, so $U D_k U$ is proportional to $D_k$. The final pole has $s=a m_1m_2$ in both cases. The same static anisotropy acts before, during and after the crossing.

## 4 · The midpoint operation follows from the moving clock

Here is a norm estimate including the overlapping interactions. For $v=u-\pi N$, $x=v/(2N)$ and $p=2N-1$ the state $T(v)|s\rangle$ has

```math
 \langle L_z\rangle=s\cos^p x,\qquad
 \langle L_z^2\rangle=\frac1{2N}+\frac{2N-1}{4N}(1+\cos^{2N-2}(2x)).
```

In the product representation $J_x^2$ gives commuting pair gates $`\exp(-ix\,\sigma_x^{(i)}\sigma_x^{(j)}/2)`$ up to a scalar. For one $z$ factor each spectator contributes $\cos x$. For two factors the mutual gate commutes with their product. In the $x$ basis the two flipped spins have opposite or equal labels with equal weights. The spectators contribute one in the first case and $\cos(2x)$ apiece in the second. Summing diagonal and pair terms gives the stated moments.

The cancellation in the second moment matters. For every real $v$,

```math
 \|(L_z-s)T(v)|s\rangle\|^2
 =2(1-\cos^p x)-\frac p{2(p+1)}(1-\cos^{p-1}(2x))
 \le 2x^2+p^2 x^4
 \le\frac{v^2/2+v^4/4}{N^2}.
```

Use $1-\cos^p x\le p x^2/2$ and Taylor's lower bound $1-z^r\ge r(1-z)-r(r-1)(1-z)^2/2$ on $[-1,1]$ for $r=p-1\ge1$. Insert $2x^2-2x^4/3\le1-\cos(2x)\le2x^2$. For $p=1$ the subtracted term vanishes.

Focus a freely moving Gaussian near the midpoint. Define

```math
 f_r(y)=\pi^{-1/4}(1+ir)^{-1/2}\exp[-y^2/(2(1+ir))],
 \qquad F(\chi,u)=e^{i(\chi-u/2)/\epsilon} f_{v/N}(\chi-v).
```

Use $F(\cdot,0)$ at the entrance. It has mean momentum one and variance $\epsilon^2/2$. It starts a distance $\pi N$ away. It obeys the exact free clock equation. Set $d_s=\langle s|U|a\rangle$. With the Casimir phase removed compare the exact solution to

```math
 w(\chi,u)=F(\chi,u)\sum_{s=\pm1} d_s e^{iskG(\chi)} T(v)|s\rangle .
```

At entrance $T(-\pi N)U=I$, and replacing $G$ by zero costs exponentially little in norm because of the Gaussian tail. For each summand, remove $d_s$ and the phases. The residual of $i\epsilon\partial_u-A_k$ with Casimir removed is

```math
 \epsilon k g f_{v/N}(L_z-s)T(v)|s\rangle
 +\epsilon^2\bigl[ isk g f_{v/N}' + isk g' f_{v/N}/2
                       -k^2g^2 f_{v/N}\bigr] T(v)|s\rangle ,
```

where the argument is $\chi-v$. For $0\le u\le7N$ the width parameter obeys $|v/N|\le4$. On the support of the residual, $0\le\chi\le1$, the Gaussian is bounded by $\pi^{-1/4}\exp[-(\max(0,|v|-1))^2/34]$ and its derivative by this envelope times $1+|v|$. The pole estimate therefore bounds the residual norm by a constant times $\epsilon^2(1+v^2)$ times that Gaussian envelope. Its integral over the entire real $v$ axis is $O(\epsilon^2)$. Unitarity divides the integrated residual by $\epsilon$, giving a **uniform $O(1/N)$ state error**. Waiting through a time of order $N$ causes no secular error in this estimate because the residual follows the crossing.

For $6N\le u\le7N$ the outgoing Gaussian is beyond the interaction up to exponentially small tails. Replacing $G$ by $\pi/4$ gives the ideal output $F T(u-2\pi N) U D_k U|a\rangle$. This proves the midpoint rule without an instantaneous kick or an external clock.

## 5 · The clock accuracy is measurable

For $\delta=u-2\pi N$ the ideal wrong probability is exactly

```math
 P_0(\delta)=\tfrac12\left[1-\frac{N}{N+1}\cos^{2N-1}\left(\frac{\delta}{2N}\right)\right].
```

For the full evolution $|\sqrt{P_{\rm wrong}}-\sqrt{P_0}|\le C/N$ uniformly in the late interval. Apply the square root of the wrong effect to the norm estimate. Thus at the center $P_{\rm wrong}=1/[2(N+1)]+O(N^{-3/2})$ on a fiber. The nominal read is deliberately a noisy binary function of a smooth coordinate. A different coordinate decision need not have this leading error.

At $\delta=\lambda\sqrt N$ the contrast $1-2P_{\rm wrong}$ tends to $\exp(-\lambda^2/4)$. With area reading $\log t=2\pi N+\lambda\sqrt N$ and $b=1+\xi/\sqrt N$ it tends to $\exp[-(\lambda-2\pi\xi)^2/4]$. For a distribution of $\xi$ average this curve. With a fixed absolutely continuous $b$ distribution supported on $[0.96,1.04]$ and $\log t=2\pi N$, almost every fiber loses contrast and the mean success tends to one half by bounded convergence. These statements concern this particular readout.

A normalizable family supported on $|b-1|\le N^{-3/4}$ retains success tending to one throughout $|\log t-2\pi N|\le N^{1/4}$. A rescaled real smooth bump gives initial dilation spread $O(N^{-1/4})$ for $-i\epsilon(b\partial_b+1/2)$. The initial rotor energy coefficient is $(1+1/N)/2+1/(4N)$ up to the exponentially small interaction tail. The two wave pairs contribute eight and the clock $1/2+1/(4N^2)$. Keeping these densities finite still requires $V/\hbar=N$. A long wait, a distant initial clock and a narrow geometric rate packet are resources. There is no claim of small late gravitational backreaction or of identical geometry for agreement and disagreement.

### A sharper fixed smooth readout

Choose a smooth function $e(q)$ between zero and one with $e(q)=1$ for $q\ge1/2$, $e(q)=0$ for $q\le-1/2$ and $e(-q)=1-e(q)$. Report agreement with probability $e(q)$. At the ideal central time the distribution of $(1+m_1m_2 q)/2$ has density $(2N+1)p^{2N}$, so the wrong probability is at most $(3/4)^{2N+1}$. The norm estimate gives **$O(N^{-2})$ actual wrong probability** at the center.

The same power holds on every fixed bounded interval of $\delta$. Put $r=m_1m_2$. Conditional on $j$, the beta law in section 2 gives mean $\mu_j=aj/(N+1)$ and variance $(1-\mu_j^2)/(2N+3)$ for $q$. For the ideal output the pole estimate of section 4 yields

```math
 \mathbb E(1-r\mu_j)^2\le \frac{2+\delta^2+\delta^4/2}{N^2}.
```

Indeed $1-r\mu_j$ differs from $1-ra j/N$ by at most $1/N$. Bound $1-\mu_j^2\le2(1-r\mu_j)$ and apply Cauchy–Schwarz. Then $\mathbb E(1-rq)^2=O((1+\delta^4)/N^2)$. The wrong effect is bounded by $4(1-rq)^2$. Applying the state estimate once more gives the same probability order for the full dynamics. In particular $|b-1|\le c/N$ and a bounded offset of $\log t$ suffice for $O(N^{-2})$ error with bounded initial dilation spread for a rescaled smooth packet. The wider $N^{-3/4}$ family and its $N^{1/4}$ offset above give $O(N^{-1})$ error with vanishing initial dilation spread. The Gaussian contrast profile was derived for the linear effect.

## 6 · What sets the minimum time for this instrument?

The same group algebra gives a lower bound even with the moving quantum clock. Compare $k=0$ with $k=\pm2$ for identical initial clock and rotor data on a fixed left label. Use a deadline $T$ in $u$ units and set

```math
 \mathcal D_k(T)=\int_0^T \|g(\chi)\psi_k(u)\|\,du .
```

Here $\psi_k$ is the exact joint state after factoring out the commuting waves. This quantity measures exposure in amplitude norm. The weaker inequality $`\mathcal D_k\le T\|g\|_\infty`$ holds for every input.

Under the undriven evolution $k=0$ put $Z(v)=T(v)^\dagger L_z T(v)$, where $T(v)$ still denotes the twisting unitary. The raising operator $B=L_y+iL_z$ satisfies $[L_x,B]=\epsilon B$, so

```math
 T(v)^\dagger B T(v)=B\exp[iv(L_x+\epsilon/2)],\qquad
 \|[L_z,Z(v)]\|\le\epsilon(1+2|v|).
```

For the inequality use $`\|B\|\le2`$, $`\|[L_z,B]\|\le\epsilon`$ and integrate the commutator of the exponential using $`\|[L_z,L_x]\|\le\epsilon`$. Taking the imaginary part gives the bound for $Z$.

The free pullback of the plus effect over the remaining time is $M_0(T-u)=(1+aN Z(T-u)/(N+1))/2$ on the chosen sector. It commutes with the entire clock algebra. Differentiate its expectation on $\psi_k(u)$. Only the commutator with $-\epsilon k g L_z$ remains and evolution divides by $\epsilon$. Integrating the derivative gives

```math
 |\Pr_k(+)-\Pr_0(+)|
 \le \frac{|k|}{2N}\int_0^T (1+2(T-u))\|g\psi_k(u)\|\,du
 \le \frac{|k|}{2N}(1+2T)\mathcal D_k(T).
```

Thus **order-one contrast requires at least order $\sqrt N$ time** even if the clock remains in contact throughout. **Bounded exposure requires at least order $N$ time.** The constructed family has bounded exposure up to $7N$. The comparison packet gives a Gaussian integral on the support of $g$, and the uniform state error contributes only $`7N\,O(1/N)`$. Its time order is therefore sharp for the stated output and bounded exposure. This is an order estimate, without a claim that $2\pi$ is optimal.

The lower bound on the time order also covers any fixed smooth function $e(q)$, including the sharper effect. Right rotations about the $z$ axis make its compression diagonal. Taylor expansion using the conditional mean and variance above gives $e(aL_z)+O(1/N)$ in operator norm. Apply the comparison to $e(aL_z)$, adding $O(1/N)$ to the final probability difference. Extend $e$ smoothly with compact support outside the observed range. Fourier inversion and the exponential commutator bound give $`\|[L_z,e(aZ(v))]\|\le C_e\|[L_z,Z(v)]\|`$ with finite constant given by the absolute first moment of the Fourier transform in the inversion convention. The conclusion applies on either alignment and to their mixture. It assumes no additional sign-bearing input or sign-dependent preparation.

## 7 · Other controls at a fixed deadline

A separate obstruction applies to an already encoded relative phase. In any fixed finite collection of spin sectors with scaled variables $L_i=J_i/N$ of norm at most one, allow scalar polynomials $H(u)$ in those variables with uniformly bounded coefficients and degree. Define $B(u)$ by pulling a terminal effect $M$ back from the deadline $T$ to $u$. Suppose $`\max_i\|[L_i,M]\|\le C\epsilon`$. The orientation effect compressed to the conserved sector above satisfies this condition. Let $K(u)$ be the sum of the absolute coefficients of all words in $H$ weighted by their squared degrees.

Jacobi's identity and unitary transport give, for $`D(u)=\max_i\|[L_i,B(u)]\|`$,

```math
 D(u)\le C\epsilon+\int_u^T K(r)D(r)\,dr.
```

Indeed commuting a degree $d$ word with $L_i$ gives at most $d$ words times $\epsilon$, each with commutator against $B$ bounded by $dD$. The evolution divides by $\epsilon$. Hence the effect between the two poles is bounded by $C\exp(\int_0^T K)/(2N)$ by their $L_z$ gap of two. A bounded integrated control of this type cannot extract order-one contrast from the two phases. A rotation exchanging poles is possible quickly. Exchanging them and combining their amplitudes are distinct demands. This elementary bound concerns polynomial spin controls with scalar coefficients, without an unbounded clock in that comparison stage.

More generally the fixed-time semiclassical propagation principle has the same consequence for smooth scalar geodesic gates on compact targets. For a fixed smooth compactly momentum-supported symbol the pulled-back observable equals quantization of its classical pullback plus an operator-norm $O(\epsilon)$ remainder at bounded times by Egorov's theorem. The leading operator has commutator $O(\epsilon)$ with a smooth first-order scaled rotation generator. On eigenvectors separated by a fixed charge gap its off-diagonal element is therefore $O(\epsilon)$, and the remainder already has that size. See [Rivière on the Egorov expansion, p. 39](https://arxiv.org/pdf/0809.0230#page=39) and [Macià on the fixed-time limit and its failure on longer scales](https://arxiv.org/abs/0712.1006). This argument does not cover singular controls, arbitrary terminal projectors, growing arrays of degrees of freedom or long times. It gives no universal linear lower bound on the waiting time.

## 8 · Checks and remaining conditions

The [script](control.py) diagonalizes the finite spin generators, integrates the orientation law, tests the moment inequality and varies the read time, parity of $N$, alignment and signs. A separate split-step Fourier calculation evolves the coupled clock and rotor through the pulse in the moving frame. It uses a periodic box of length 20, keeps the interaction over $-8\le v\le9$ and uses free propagation outside. The [saved replay](control.txt) includes one refinement at fixed box and time cut, plus a wider box and longer interaction interval at the original resolution. This numerical comparison is approximate. The analytic estimate uses the infinite line.

The route replaces R238's two circular comparisons and abstract exchange gate with a different instrument. It uses the same sign-carrying fields and an explicitly chosen group target. The direction effect can exchange kinetic energy and is not subject to the separate invariant free-energy menu of R238. Measuring it is granted. The classical action is local, while quantization here retains a homogeneous collective rotor only. Supplying its mounting, preparing the spin sector, showing stability to inhomogeneous perturbations, and delivering a durable bit to a localized reader within a fixed spacetime budget remain physical problems.
