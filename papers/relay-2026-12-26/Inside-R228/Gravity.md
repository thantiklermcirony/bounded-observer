# Can the recorder tell which gravitational law was running?

**Daniel John Murray · The Bounded Observer · R228 · Analytical draft and numerical tests**

[Guide](README.md) · [Code](gravity.py) · [Numerical checks](gravity.txt) · [Common recorder](coupled.py)

Two worlds start with the same spatial geometry, its rate of change, waves, fluid, counter and blank tags. They have different laws for gravity. Can the apparatus keep writing in both? Yes. Can its completed records detect the difference? The answer depends on the precision and on the family of laws being compared.

* **A single tag can expose missing initial data.** In metric $f(R)$ gravity a nonlinear scalar-curvature law permits a hidden initial degree of freedom. Its first effect on a particular homogeneous tag is fourth order in the counter span. If the ordinary metric and matter initial data must suffice to predict even this tag for every admitted preparation, the law within this family must be affine on the accessible interval.
* **A single ideal history can select that same law within the family.** In the anisotropic example, the material writes enough information to recover the gravitational response to shear. An exact fit to the Einstein-generated records forces $f$ to be affine on an interval even when constants can be refitted.
* **There is no uniform finite-precision guarantee.** One family approaches all the Einstein tag readings together while its initial null focusing differs by a fixed amount. Even an unlimited subdivision into tags on each of finitely many carriers cannot overcome that limit within this readout model.
* **Homogeneous histories have exact blind spots.** An explicit modification outside the family is invisible for the entire experiment. A suitable inhomogeneous perturbation changes its linearized equations.

These are conditional statements about mathematical models. The requirement of sufficient initial data is a physical hypothesis. The numerical exercise uses generated records. No measurements of nature or claim of a general uniqueness theorem for gravity enter.

## 1 · Keep the apparatus fixed

Use $+---$ and $g=dT^2-h_{ij}(T)dy^i dy^j$ on a flat three-torus. Dots are proper-time derivatives. Put

```math
 K=\tfrac12 h^{-1}\dot h,\quad \Theta=\mathrm{tr}\,K,\quad
 B=K-\tfrac{\Theta}{3}I,\quad V=\sqrt{\det h},\quad n=n_0/V .
```

Thus $\dot V=\Theta V$. Let $A_0,A_1$ be homogeneous real waves and use six pairs $A_j(\cos(k_j\cdot y+\varphi_j),\sin(k_j\cdot y+\varphi_j))$ for $j=2,\ldots,7$. The covectors are the three coordinate covectors and their three pairwise sums. Put $k_0=k_1=0$. Let $S=\sum A_j^2k_j k_j^T$ and $\omega_j=k_j^Th^{-1}k_j$. The paired modes keep the total stress homogeneous. Assume the reciprocal mean-field model

$$
 \ddot A_j=-\Theta\dot A_j-(\mu^2+\lambda n+\omega_j)A_j,\qquad
 \dot t=\lambda A_0^2,\qquad L=dT/dt .
$$

The fluid has energy density $\rho_f=mn+b n^{4/3}+\lambda n|A|^2/2$ and pressure $P_f=b n^{4/3}/3$. The canonical wave energy is $\rho_w=(|\dot A|^2+\mu^2|A|^2+\mathrm{tr}(h^{-1}S))/2$. Their sum $\rho$ has trace of stress

$$
 \tau=mn+\lambda n|A|^2/2-|\dot A|^2+\mathrm{tr}(h^{-1}S)+2\mu^2|A|^2 .
$$

The spatial anisotropic part of the stress with the first index raised by $h^{-1}$ is $(h^{-1}S)^\circ$, where the circle subtracts a third of the trace times $I$. The scalar mass shift in the wave equation comes from the interaction energy in the fluid. The fluid gains power $\lambda n A\cdot\dot A$ in addition to volume work, balancing the loss in the wave equation. This gives covariant conservation of the combined source. There is no momentum in these coordinates.

The counter uses a canonical momentum initially $1/2$ and per-particle energy $\lambda A_0^2(p^2+1/4)$. For each of the thirteen other real components $\Phi_i$, equatorial pointers have conserved excitation means $1/2$ and diagonal interaction energies $\lambda\Phi_i^2 b_j(t)$ for their excited levels. Nonnegative gates $b_j$ including a spare sum to one. The mean gate force on the counter therefore vanishes. Each tag stores the phase $\int b_j(t)(\Phi_i/A_0)^2dt$. The negative Pauli $y$ mean is its sine. The homogeneous ratio and the sums of phases within each pair give integrals of $f_j^2$, where $f_j=A_j/A_0$ for $1\le j\le 7$. Assume a known phase branch and work with nonvanishing, positive amplitudes. These are expectation-level statements. The quantum fluctuations of the source are outside these evolution equations.

### A different equation with the same matter

Allow a metric scalar-curvature action with smooth function $f(R)$, distinct from the ratios $f_j$. Write $q=f_R>0$ and $\kappa>0$ constant. The metric equation is

```math
 q\,\mathrm{Ric}_{ab}-\tfrac12 f g_{ab}
 +g_{ab}\Box q-\nabla_a\nabla_b q=\kappa T_{ab}. \tag{1}
```

See [Sotiriou and Faraoni, equations (6) and (8)](https://arxiv.org/pdf/0805.1726) for the established metric theory and trace equation. Here $R=-2\dot\Theta-\Theta^2-\mathrm{tr}(K^2)$, $R_{TT}=-\dot\Theta-\mathrm{tr}(K^2)$ and the spatial Ricci block is $h(\dot K+\Theta K)$. These fix all curvature signs.

Write $J=qR-f$. The time constraint, spatial trace-free equation and trace give

```math
 q\left(\frac{\Theta^2}{3}-\frac{\mathrm{tr}\, B^2}{2}\right)
       +\Theta\dot q+\tfrac12 J=\kappa\rho ,
```

$$
 \frac{d}{dT}(qVB)=\kappa V(h^{-1}S)^\circ,\qquad
 3(\ddot q+\Theta\dot q)=\kappa\tau-qR+2f . \tag{2}
$$

In the first formula $`\mathrm{tr}\, B^2`$ denotes the trace of the matrix square. The extra term in the shear equation follows from $`\nabla_i\nabla_j q=-(hK)_{ij}\dot q`$. The case $f=R$ is Einstein gravity with zero cosmological constant.

## 2 · What does one more initial scalar do to a record?

Suppose $f_{RR}\ne0$ on an open interval where $q>0$. Fix expanding initial $h,K$ with $\Theta>0$, the fields and their first derivatives, number density and all internal states. Hold the law and all constants fixed. Choose two distinct nearby initial $R$ in the interval. For each, choose $\dot q$ from the first equation of (2). This is possible since $\Theta\ne0$.

These are actual local homogeneous solutions. Invert $q=f_R(R)$ on the interval. Evolve $q,\dot q$ from the trace, $\Theta$ from the scalar curvature formula, $B$ from the shear equation, and the remaining variables as in section 1. The ordinary differential system is smooth on the regular patch. Symmetry of $h$ and $hK$ is preserved. The residual of (1) has vanishing trace, vanishing spatial trace-free block and vanishing time-space components. If its time component is $C$, its spatial block is $Ch/3$. Its divergence vanishes by the curvature identity and stress conservation, so $\dot C+4\Theta C/3=0$. The initial constraint propagates.

Primes denote counter differentiation. The homogeneous pair has constant $V(A_0\dot A_1-A_1\dot A_0)$ by its common wave equation. Hence

$$
 (\log|f_1'|)'=L(-\Theta-4\dot A_0/A_0).
$$

Require $f_1(0)f_1'(0)\ne0$. At the initial slice both solutions share $L,L',f_1,f_1',f_1''$ and $\ddot A_0$. The scalar curvature formula gives $\Delta\dot\Theta=-\Delta R/2$. One more derivative therefore gives

$$
 \Delta f_1'''(0)=\tfrac12 f_1'(0)L(0)^2\Delta R(0) .
$$

Use a single completed gate $\sin^2(\pi t/a)$ on $0\le t\le a$ and zero elsewhere. For sufficiently small $a$ the difference between its two stored phases obeys

```math
 \boxed{\displaystyle
 \Delta\theta=\frac{f_1(0)f_1'(0)L(0)^2}{6}\,\Delta R(0)
      \frac{1-3/\pi^2}{8}\, a^4+O(a^5).} \tag{3}
```

Indeed the first difference of $f_1^2$ is cubic and $`\int_0^1u^3\sin^2(\pi u)\,du=(1-3/\pi^2)/8`$. The phase difference changes the distribution of the final binary read. A single outcome cannot specify that distribution.

**Conditional selection by initial data.** Demand that the ordinary metric, extrinsic curvature, matter and apparatus data above suffice to fix the distribution of every such tag. Admit all regular local solutions of (1) in the tested curvature domain. Then no open interval there can have $f_{RR}\ne0$. By continuity $f=a_1R+a_0$ on a connected domain, giving Einstein's equation with $\kappa/a_1$ and $\Lambda=-a_0/(2a_1)$. Conversely an affine law in this class has no extra scalar data and the homogeneous evolution is locally unique on consistent ordinary data.

The scalar could physically exist. A law might also restrict admissible branches by a boundary condition. The sufficiency demand excludes such additional observable information by assumption. Finite memory does not imply it.

## 3 · Can an actual ideal record select the law without that demand?

On the R227 preparation the answer within the stated class is yes. Here the input is an **entire ideal record** generated in the Einstein model. We only ask which other laws could fit it. We continue to assume the common wave operator, known mode pattern, fixed relative channel calibration, constant common coupling, homogeneous geometry and the specified sources of anisotropic stress.

Put $F=V/L^2$ and $Q=L^2h^{-1}$. Subtracting the reference equation from the other wave equations gives

$$
 (F f_1')'=0,\qquad
 k_j^T Q k_j=-\frac{f_j''-f_1''f_j'/f_1'}{f_j}\quad(j\ge2).
$$

The six independent spatial dyads fix $Q$. Then $F=c/|f_1'|$, $L=F\sqrt{\det Q}$ and $h=L^2 Q^{-1}$ for one positive constant $c$. These equations can be applied in any chosen common unit. Rescaling $L$ by $s$ rescales $h$ by $s^2$.

Now put

$$
 U=VB,\qquad D=\left(h^{-1}\sum_j f_j^2 k_jk_j^T\right)^\circ,\qquad
 z=\lambda q/\kappa .
$$

The sum in $D$ runs over the spatial modes only. Since $L A_0^2=1/\lambda$, (2) gives the exact counter identity

```math
 \boxed{\quad z(t)U(t)-z(t_0)U(t_0)=\int_{t_0}^t V D\,dt .\quad} \tag{4}
```

At a zero of initial shear $U(t_0)=0$. Each later nonzero component of $U$ gives $z$ by division. More generally independent endpoint matrices $U(t_0),U(t)$ determine both endpoint values by two projections. Rescaling $L$ by $s$ multiplies $U$ by $s^2$ and the integral by $s$. Consequently constancy of $z$ is independent of the unit.

Use $h(0)=I$, $K(0)=H_0 I$, $n_0=1/2$, $\mu^2=\lambda=\kappa=m=1$, $b=0.3$, $\Lambda=0$. Use $A=(1,0.6,0.4,0.4,0.4,0.4,0.4,0.4)$, $\dot A_j/A_j=(0.25,-0.3,0,0,0,0.5,0.5,0.5)$ and $H_0=\sqrt{\rho(0)/3}>1$. At the start $S$ has diagonal $0.48$ and off-diagonal $0.16$. Thus $U(0)=0$ and $U$ immediately becomes nonzero. For the ideal Einstein record (4) supplies constant $z$. Every exact fit matching its ratios must also have constant $z$ in its own unit, hence constant $f_R(R(t))$ on this short interval.

The curvature really changes. The matter trace at zero is $6.9451$. Differentiating it with the wave and density equations gives

$$
 \dot\tau(0)=4.785-4.8306 H_0<0.
$$

For example the constant part is $(6\mu^2+3\lambda n) A\cdot\dot A+4\sum_j\omega_j A_j\dot A_j=7.5(0.382)+4(0.48)$. The coefficient of $H_0$ is $3(-1.08+2(0.2149))-2(1.44)$. In the Einstein solution $R=-\tau$. Rescaling the metric preserves nonconstancy.

**It follows that every exact metric $f(R)$ fit is affine on an interval of sampled curvature.** If $f$ is real analytic on a connected domain containing that interval the identity continues throughout the domain. For a smooth law alone, it need not. The result allows constant mass, density and coupling parameters to be refitted consistently. Additional anisotropic matter, unknown relative wave gains or a drifting coupling could defeat the inference. The record used here was generated with the Einstein law, so this is an identifiability theorem.

## 4 · Keep the writer and change the focusing

Compare the preparation in section 3 to

$$
 f(R)=R-\alpha R^2,\quad \alpha>0,\quad
 q=1-2\alpha R,\quad q(0)=1,\quad\dot q(0)=0 .
$$

Use identical initial geometry and matter through first derivatives. The initial time constraint agrees exactly because $J=-(q-1)^2/(4\alpha)$ is zero initially. The scalar equation reduces to

$$
 \ddot q+\Theta\dot q+\frac{q-1}{6\alpha}=\frac{\tau}{3} . \tag{5}
$$

Consequently $\ddot q(0)=\tau(0)/3$ and $R(0)=0$ for every positive $\alpha$. The sign in the action follows the curvature convention in section 1. The recorder and reciprocal couplings continue to operate.

For a comoving unit-frequency null tangent $k=(1,v)$, $v^Thv=1$, put $\mathcal S=T(k,k)$ and $\mathcal F=\mathrm{Ric}(k,k)$. Equation (1) gives

```math
 q\mathcal F=\kappa\mathcal S+\ddot q-\dot q\,v^T hK v .
```

At the initial event $\mathcal F=\mathcal S+2.315033\ldots$ throughout the comoving sky. Perpendicular and parallel to the axis $(1,1,1)$ the matter sky values are $1.7736401$ and $2.2536401$, respectively. Thus $\mathcal F/\mathcal S$ is $2.3052441$ and $2.0272418$ in the alternative. No single rescaling of matter gives the observed focusing.

The comoving angular derivatives alone would miss this offset. For a boosted reader write $w$ for the Doppler normalization of $k$. The normalized sky readings become $\mathcal S/w^2$ and $(\mathcal S+\ddot q(0))/w^2$. The wedge of their angular differentials is

```math
 -2\ddot q(0)\,w^{-5}\,d\mathcal S\wedge dw .
```

Choose orthonormal axes $x$ parallel to the symmetry axis and $y,z$ perpendicular. At the sky direction $(x+y)/\sqrt2$, a boost along $z$ gives nonzero derivative of $w$ along $z$ and independent variation of $\mathcal S$ along $x-y$. This violates the R226 premise that any change invisible to first order in the material sky is invisible to first order in focusing. The counterexample uses the physical stress of the wave and fluid sectors as specified. Moving a geometric scalar into a redefined effective stress changes the experiment.

Equation (3) applies to this pair of different laws as well, since its derivation only uses the shared initial data and the kinematic curvature formula. Here $\Delta R(0)=6.9451$ and the predicted coefficient of $a^4$ is $-0.0199404$. For $\alpha=0.1$ the simulated phase difference divided by $a^4$ goes from $-0.017478$ at $a=0.04$ to $-0.019600$ at $a=0.005$.

## 5 · A shear test using four endpoints and the records between them

In the permutation-symmetric preparation one axis mode and one paired-sum mode suffice alongside the homogeneous reference and comparison. Their positive ratios are $f_a,f_b$ and their reconstructed quadratic forms are $M_a,M_b$ from section 3. Let $X,Y$ be the eigenvalues of $Q$ parallel and transverse to $(1,1,1)$. Then $3M_a=X+2Y$ and $3M_b=4X+2Y$. Hence

```math
 X=M_b-M_a,\quad Y=2M_a-M_b/2,\quad
 G=\tfrac12\log(Y/X),\quad L=F\sqrt X\,Y .
```

If $h_\parallel,h_\perp$ are the spatial metric eigenvalues, $G=\tfrac12\log(h_\parallel/h_\perp)$ and $V\dot G=U_\parallel-U_\perp$. Starting at any fixed counter value in the tested interval form the primitives

```math
 W=\int F\left[X(f_a^2+4f_b^2)-Y(f_a^2+f_b^2)\right]dt,\qquad
 \xi=\int\frac{dt}{FL},\qquad
 M=\int W\,d\xi .
```

By (4), $`z\,dG/d\xi=W+\text{constant}`$. If $z$ is constant, $G$ is a constant plus a linear combination of $\xi$ and $M$ with coefficient $1/z$ on $M$. This eliminates any unknown starting shear.

Across three successive intervals take slopes $s_i(H)=\Delta_i H/\Delta_i\xi$. Whenever the denominators are nonzero, an Einstein fit therefore requires

$$
 C_i=\frac{s_{i+1}(G)-s_i(G)}{s_{i+1}(M)-s_i(M)},\qquad
 C_1=C_2>0 .
$$

Only second derivatives of ratios are needed. The quotient $C_2/C_1$ is independent of the unit. For a variable $z$ the individual coefficients are contrasts and need not equal the instantaneous inverse response. A single equality can also occur by cancellation.

The script uses four counter boundaries $1/8,5/16,1/2,11/16$, signed pointer expectations for completed raised-cosine windows, centred differences and trapezoidal integrals. It holds the time evolution and constants aside in the contrast calculation. No spatial distances are supplied. The pairing and permutation symmetry are given. The inverse uses $F=1/|f_1'|$.

| Counter spacing | $C_2/C_1$ in Einstein run | $C_2/C_1$ with $\alpha=0.1$ |
| --- | ---: | ---: |
| $1/32$ | 0.990270 | 0.812158 |
| $1/64$ | 0.997553 | 0.790051 |
| $1/128$ | 0.999387 | 0.784266 |
| $1/256$ | 0.999847 | 0.782803 |
| $1/512$ | 0.999962 | 0.782436 |

**A failed test is retained.** With a particular deterministic error bounded by $10^{-9}$ in each binary expectation, both runs at spacing $1/64$ give a negative first coefficient. These estimates cannot support an attractive Einstein fit. The control run also failed, so the disturbed comparison cannot discriminate the laws. The table demonstrates the calculation on synthetic expectation data. It gives no finite-sample accuracy guarantee.

## 6 · A fixed initial focusing error can survive vanishing record error

On any fixed compact regular expanding interval of the Einstein run, with $A_0$ bounded away from zero, take the solutions of section 4 with $\alpha\downarrow0$. Then, for a constant independent of the number and placement of the nonnegative gates,

```math
 \boxed{\displaystyle
 \sum_{i,j}|\theta^{(\alpha)}_{ij}-\theta^{(0)}_{ij}|
     \le C\alpha\quad\text{per carrier},\qquad
 \mathcal F^{(\alpha)}(0)-\mathcal F^{(0)}(0)=\tau(0)/3 .} \tag{6}
```

The bound compares the same gated experiment over the same counter interval. It excludes independent optical readings, measurements of the extra scalar and feedback during the write. Use a slightly larger regular interval in proper time for any counter endpoints to be compared.

### Proof

Set $u=q-1$, $p=\dot q$ here denoting the scalar velocity, and $\Omega^2=1/(6\alpha)$. On a compact neighbourhood of the Einstein trajectory with $\Theta>0$, positive metric and bounded fields, $\tau,\dot\tau$ are bounded independently of $\Omega$. Indeed the derivative of $\tau$ uses $K,\ddot A$ and the density derivative, with no metric acceleration. From (5) the oscillator energy $E=(p^2+\Omega^2u^2)/2$ satisfies

$$
 \dot E=p\tau/3-\Theta p^2,\qquad E(0)=0 .
$$

Integrate the first term by parts. Up to any time in the fixed interval the maximum energy obeys $E_{\max}\le C_1\sup|u|\le C_1\sqrt{2E_{\max}}/\Omega$. Thus $p=O(\Omega^{-1})$, $u=O(\Omega^{-2})$, and both $p^2$ and $J=-3\Omega^2u^2/2$ are $O(\Omega^{-2})$.

To avoid losing one power through the oscillating scalar velocity, take the expanding root of the constraint and complete its square,

```math
 H_*=\Theta+\frac{3p}{2q}
 =\sqrt{\frac{3\rho}{q}+\frac32\mathrm{tr}(B^2)
                  -\frac{3J}{2q}+\frac{9p^2}{4q^2}} .
```

Use variables $q h$, $q V B$, $A$, $\Pi=V\dot A$ and $t$. Their equations are

```math
 \begin{aligned}
 (q h)^{\displaystyle\cdot}&=2(qh)(B+H_*I/3),\\
 (qVB)^{\displaystyle\cdot}&=V(h^{-1}S)^\circ,\\
 \dot A_j&=\Pi_j/V,\qquad
 \dot\Pi_j=-V(\mu^2+\lambda n+\omega_j)A_j,\qquad
 \dot t=\lambda A_0^2 .
 \end{aligned}
```

Recover $h,V,B$ algebraically. All right sides are smooth functions of these variables and $q,p^2,J$ on a fixed compact neighbourhood. The radicand is bounded away from zero there. At $q=1,p=J=0$ these are the Einstein equations in the stated variables. The initial transformed data agree. The uniform perturbation of the right sides at fixed transformed state is $O(\Omega^{-2})$. The differential inequality for the state difference is bounded by a constant times that difference plus $O(\Omega^{-2})$. Integration gives a uniform $O(\Omega^{-2})$ difference for the transformed variables over the interval.

For clarity, apply the estimates up to the first exit from a small neighbourhood of the regular expanding solution. The bounds put $h,B,A,\dot A,t$ within $O(\Omega^{-2})$ and $\Theta$ within $O(\Omega^{-1})$ of their original values, and keep $q$ near one. Thus for sufficiently large $\Omega$ they prevent such an exit. The smooth ordinary differential equations continue for each fixed $\alpha>0$. Because $\dot t$ has a lower bound, passing to the shared counter coordinate preserves the $O(\alpha)$ bound for the field amplitudes and their squared ratios.

Finally $\sum_j b_j=1$ and $b_j\ge0$, so the sum of absolute phase differences is bounded by the time integral of the sum of absolute differences of the squared ratios. The spatial factors within each pair sum to one in squares. This proves (6). In (3) the expansion is at fixed law as the gate shrinks. Its remainder need not be uniform as $\alpha\to0$. A fixed initial curvature discrepancy and a small integrated phase are compatible.

### What that means for a finite memory

For independent equatorial tags, the two final pure states of $N$ carriers have squared overlap equal to the product of $\cos^2(\Delta\theta_{ij}/2)$ over all tags and carriers. For two pure states the largest possible probability difference over binary tests is the square root of one minus the squared overlap. This follows by diagonalizing the difference of their rank-one projectors on their two-dimensional span. Using $1-\prod(1-x_i)\le\sum x_i$ for $0\le x_i\le1$ gives

$$
 \sup_{\text{tests}}|\Pr_\alpha(1)-\Pr_0(1)|
       \le \tfrac12 C\alpha\sqrt N .
$$

This includes joint final measurements. Even for entangled preparations with the same assigned phase dynamics, each phase generator has norm one. A telescoping bound on the difference of the two diagonal unitaries gives at most $NC\alpha$ in operator norm. The pure-state probability difference is bounded by their vector distance, and an untouched ancilla does not change this bound. Such a preparation must preserve the stipulated mean source to use the same histories. Neither estimate grants access to the geometry by a different apparatus.

Thus no finite number of such carriers can uniformly decide these two families with an advantage bounded away from zero as $\alpha$ shrinks. A fixed nonzero $\alpha$ could still be detectable. A prior bound on rapid curvature change, a different readout or a narrower set of laws would change the question.

The script integrates the summed absolute squared-ratio differences up to counter $0.8$ using 3,201 samples. The ratios of this integral to $\alpha$ are approximately $1.3270$, $1.5029$, $1.6197$, $1.6482$, $1.6511$ for $\alpha=10^{-2}$ down to $10^{-6}$. These are numerical checks. The proof only claims a finite bound on regular intervals.

## 7 · A law the entire homogeneous experiment misses

Consider adding to a metric action

```math
 \beta\int\sqrt{|\det g|}\,P^2\,d^4x,\qquad
 P=\tfrac12\varepsilon^{abcd}R_{ab}{}^{ef}R_{cdef},
```

with the oriented volume tensor. Every homogeneous spatially flat metric used here has a spatial inversion isometry about any point, reversing orientation. The pseudoscalar $P$ therefore vanishes everywhere for that metric. Every term of the first variation of the extra action has a factor $P$ or $P^2$ before integrating by parts. The full field equation contribution vanishes on this background even against inhomogeneous variations. All original homogeneous solutions, matter and records survive for every $\beta$.

This term genuinely changes the metric equations. At the initial event choose local inertial axes with $x$ along the symmetry axis. Since $K=H_0 I$, the spatial curvature block is isotropic and the magnetic block is zero. The difference $R_{0x0x}-R_{0z0z}$ has magnitude $0.48$ from the Einstein shear acceleration. Take a compactly supported metric variation locally proportional to $(T+y)^2(dx+dz)^2$ in these coordinates centred at the event. Its value and first derivatives vanish there. The linearized Riemann tensor at the point is, up to sign and normalization, $J_2\otimes J_2$ with $J_2=(dT+dy)\wedge(dx+dz)$. In the contraction for $\delta P$ the isotropic parts cancel. The remaining coefficient has magnitude $8|R_{0x0x}-R_{0z0z}|$ for the unit bivector-product normalization, as checked by the integer contraction in the script.

Consequently the second variation of the extra action on this perturbation is $2\beta\int\sqrt{|\det g|}(\delta P)^2d^4x\ne0$ for $\beta\ne0$. One can move slightly inside the time interval by continuity for a variation away from its boundary. The linearized operator differs. This is an off-shell variation test. It gives no guarantee that a particular on-shell excitation, stable ultraviolet theory or detector for this correction is available.

The same reasoning makes $P^{2m}$ invisible to all action variations of order below $2m$ on this background. With no restriction on allowed curvature functions, tests confined to homogeneous solutions and finitely many perturbative orders cannot establish uniqueness. A more discriminating experiment needs access to curvature with nonzero $P$ or a justified restriction on the law class.

## Reproduction and scope

Run `python -B gravity.py` beside [coupled.py](coupled.py). The script checks the independent time and spatial equations, the scalar derivative relation and positivity at 101 times, repeats with a smaller integrator step, compares the Einstein limit to the original forward program, and prints the angular, shear, short-gate and small-$`\alpha`$ checks. See [the saved output](gravity.txt). The analytical arguments here have not been formalized in Lean. They assume the smooth metric and matter model of section 1, classical mean sources, and control of the recording interaction. No claim about the physical value of $\alpha$, the truth of a particular law or quantum gravity follows from the examples.
