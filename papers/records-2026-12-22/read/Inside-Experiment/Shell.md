[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Experiment/Shell.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A falling clock can read a message and pay for a reply

[Chapter guide](README.md) · [Plane crossing test](#6-a-separate-selection-test-using-two-crossing-beams) · [Calculation](../../collection/Inside-Experiment/shell.py) · [Numerical checks and integer bounds](../../collection/Inside-Experiment/shell.txt)

Two inward flashes arrive at the same prescribed separation in advanced time. Together they always have the same total energy. Swap which flash is brighter. A falling massive detector can tell the two messages apart **by the elapsed time on its own clock**. No label on a flash tells the detector its brightness. The brighter first flash makes the local interval longer but leaves less time afterwards to send an answer out.

Here is a classical model in three space dimensions and one time dimension. The input, clock, recording medium, fuel, outgoing flash and recoiling remnant all occupy one gravitational solution in each trial. The explicit example tolerates an absolute error of 0.10 in the inferred interval and a separate 0.10 error in reply timing. In one control, waiting four time units after the second flash allows a reply for only one of the two messages.

This is an ideal spherical shell model. The clock and memory are continuous classical variables, the recording momenta have a special blank preparation and the device operates by local interaction and decay rules specified below. It does not derive the matter law, supply a finite-dimensional quantum reader or remove the central collapse singularity.

## 1. Matter and clock

Set $G=c=1$. Use a pressureless spherical shell of constant proper mass $m$ until it replies. Its area is $4\pi R^2$ and its surface density is $m/(4\pi R^2)$. The shell represents a synchronized array of identical falling elements. Each has access only to its own encounters, with no command relayed round the sphere. Spherical symmetry is an initial condition. The motion is free of nongravitational acceleration between encounters. Self-gravity makes this different from following a test geodesic in the exterior.

An example of an internal classical action per unit fraction of the shell is

```math
 \int\!\left[I\,d\theta+\sum_{j=1}^2p_j\,dq_j
 -\left(m_*+\frac{I^2}{2J}+\sum_j\frac{p_j^2}{2D_j}\right)d\tau
 -\sum_j p_j\theta\,dN_j\right] .
```

Here $\tau$ is proper time, $J,D_j>0$, $\theta$ is an unwrapped pointer and $N_j$ is the passing fraction of the corresponding incident pulse. The two normalized markers are carried along ingoing null directions. They are identical across the trials. They can be regarded as passive species labels of the incoming matter, with no extra stress. In the impulse limit $dN_j$ has mass one at that encounter. The coupling is a pullback of a one-form to a material line. It uses no prescribed external proper time.

The equations give constant $p_j$, $`d\theta=I\,d\tau/J`$, $`dI=-\sum p_j\,dN_j`$ and $`dq_j=p_jd\tau/D_j+\theta\,dN_j`$. Start with $p_j=q_j=0$. Then the marker terms do no work, including on varying the incident labels or the material path, because the multiplying momenta vanish identically. The clock still has nonzero energy. Its rate $\Omega=I/J$ is constant, with $`m=m_*+I^2/(2J)`$. Take $J=I=0.2$, $`m_*=0.9`$, hence $\Omega=1$ and $m=1$. A reserve of 0.2 is included in $`m_*`$. The mass-density action uses fixed comoving particle counts, hence gives dust stress on this branch. Both records freeze once the markers pass. The combination $(q_2-q_1)/\Omega$ measures the gap independently of the initial phase.

This exact nonloading copy exploits a classical blank at zero momentum. Giving the blank nonzero momentum changes the clock and can load the wave. A simultaneous sharp quantum preparation of both conjugate variables would be unjustified. A magnetic moment or a real electromagnetic charge is unnecessary here. No Maxwell stress from a new charge is being omitted.

## 2. A crossing that respects the gravitational constraints

Let $A(u), B(v)$ be the inner and outer gravitational mass parameters adjacent to the material shell. Both $u,v$ here are **advanced** coordinates, normalized separately on each side. Use the ingoing Vaidya metric on each side

```math
 ds^2=-f_M\,dw^2+2\,dw\,dR+R^2d\omega^2,\qquad
 f_M=1-2M(w)/R,\qquad T_{ww}=\frac{M_{,w}}{4\pi R^2}.
```

We use $w=u,M=A$ inside and $w=v,M=B$ outside. In a gap these are Schwarzschild regions. Only the ordinary outward branch with $R>2B$, $B>A\ge0$ and $s=\dot R<0$ is needed. Dots mean proper time. The timelike dust junction and the normalization of its tangent give
$$
 \beta_A-\beta_B=m/R,\qquad
 \beta_M=\sqrt{s^2+f_M},\qquad
 E=(B-A)/m,\qquad \beta_{A,B}=E\pm m/(2R).
$$
In particular
$$
 K=\beta_B-s,\qquad
 \dot v=1/K,\quad \dot u=1/(K+m/R),\qquad
 s=\frac{f_B-K^2}{2K}.
$$
These are the usual spherical thin-shell conditions with the outer square root positive. See [Berezin and Smirnov, §§2.4–2.5](https://arxiv.org/pdf/gr-qc/0210084#page=16) on crossings with a null shell and [Smirnov, §2](https://arxiv.org/pdf/1312.7112#page=4) for the mixed matching conditions.

Assume transmitted ingoing matter has the same local energy flux on either side. Contracting with the shell tangent and normal gives
$$
 A_{,u}\dot u^2=B_{,v}\dot v^2,\qquad
 \frac{dA}{dv}=\frac{K+m/R}{K}\frac{dB}{dv}.
$$
A direct closed system in the exterior advanced coordinate is
$$
 \boxed{\frac{dR}{dv}=\frac{1-2B/R-K^2}{2},\qquad
 \frac{dK}{dv}=\frac{K(B-mK/2)}{R^2},\qquad
 \frac{d\tau}{dv}=K.} \tag{1}
$$
For a check, insert $E=(K+f_B/K)/2+m/(2R)$ in (1). Differentiating gives $dE/dv=-B_{,v}/(RK)$ as required. Conversely differentiating this algebraic relation solves for $dK/dv$ on the falling branch. The inner profile is recovered from $A=B-mE$ and $du/dv=K/(K+m/R)$. Thus nonnegative incoming flux gives nonnegative transmitted flux.

**The other junction equation also holds.** The outward normal covector on either side is $(-s,\dot w)$ in $(w,R)$. The proper acceleration projected on this normal is
$$
 a_{n,M}=(\ddot R+M/R^2+M_{,w}\dot w^2/R)/\beta_M .
$$
This follows from the radial component of the covariant acceleration, since $n^R=\beta_M$. Equation (1) gives
$$
 \ddot R=-\frac{A+B}{2R^2}-\frac{m^2}{4R^3}
               -\frac{B_{,v}}{R K^2}.
$$
Consequently $a_{n,B}=m/(2R^2)$ and $a_{n,A}=-m/(2R^2)$. Their difference cancels the angular curvature jump $(\beta_B-\beta_A)/R$ in the pressure equation. This verifies zero tangential pressure and preserves the falling branch. There is no need to impose an arbitrary incoming velocity law.

For an incident step $B\mapsto B+w$ at fixed advanced coordinate, take the limit of a nonnegative thin layer. Equation (1) has no derivative of $B$ in it. Therefore $R,K,\tau$ remain continuous, and
$$
 \boxed{\Delta s=\Delta E=-\frac{w}{RK},\qquad
 \Delta A=w+\frac{mw}{RK}.} \tag{2}
$$
The inside mass increment exceeds the outside increment. The gravitational energy assigned to the dust drops by exactly the difference. Both $K$ and $K+m/R$ are continuous, so the product of the mixed junction factors is one. This is the incoming sign of the velocity relation in [Berezin and Smirnov, equation 59](https://arxiv.org/pdf/gr-qc/0210084#page=17). The jump in the derivative of areal radius is gravitational refraction. No additional mechanical impulse from the recording mechanism is assumed. Simply carrying the outside mass jump unchanged through the detector misses a term $mw/(RK)$.

## 3. Which order gives more time?

Let $v=0$ at the first arrival. Up to $v=D$, compare profiles $B_H\ge B_L$, starting from the same pre-arrival $R_0,K_0$ and reaching the same final mass $B_f$ by $D$. Assume nondecreasing profiles, and that both trials stay on the ordinary exterior falling branch through $D$. For two steps $H$ means the first step is heavier. Their separation $D$ is specified by the launch data at advanced time normalized at infinity. It is not a clock used by the detector.

A useful feature of (1) is that the gravitational acceleration from the first flash does **not** jump the clock rate $d\tau/dv$. Instead it changes how the rate evolves. In the exterior $`0<K<2\beta_B\le2B/m`$, so $K$ increases. At matched $v$,
$$
 R_H\le R_L,\qquad K_H\ge K_L,\qquad \tau_H\ge\tau_L .
$$
To prove these inequalities, regard $(-R,K)$ as coordinates. In (1) the two off-diagonal derivatives are nonnegative since $B-mK/2>0$. More directly, at equal radius the higher $B$ and $K$ decrease the radius faster. At equal $K$ the higher $B$ and smaller radius increase $K$ faster. The usual scalar first-crossing comparison, or a small strict perturbation followed by continuous dependence, preserves both inequalities. Strict input difference over an interval gives strict inequalities at its end.

**A quantitative gap.** Put $\ell=1/(4B_f)$. Subtract the two $K$ equations, first changing $K$ at $R_H,B_H$ and then changing the mass and radius at $K_L$. The coefficient of the first difference is $(B_H-m(K_H+K_L)/2)/R_H^2\ge-\ell$ since $R_H\ge2B_f$. The other terms contribute at least $K_0(B_H-B_L)/R_0^2$. Thus

```math
 \tau_H(D)-\tau_L(D)\ \ge\
 \frac{K_0}{R_0^2}\int_0^D
  \frac{1-e^{-\ell(D-v)}}{\ell}\,(B_H(v)-B_L(v))\,dv . \tag{3}
```

The short-separation contrast for equal-time steps of first-jump difference $\delta w$ is $`K_0\delta w\,D^2/(2R_0^2)+O(D^3)`$. It has no linear term.

After the second flash there is no more incoming matter. Compare instead at equal proper time *since* that encounter. The equations are now $\dot R=(f_{B_f}-K^2)/(2K)$ and $\dot K=(B_f-mK/2)/R^2$. The same ordering holds, because $\partial\dot R/\partial K=-(1+f_{B_f}/K^2)/2<0$. Hence the heavier-first detector reaches $R=2B_f$ **earlier** on this post-arrival clock. Before any reply the remaining proper time is finite and equals
$$
 T_{\rm left}=\int_{2B_f}^{R_2}
 \frac{dR}{\sqrt{E_2^2-1+(A_2+B_f)/R+m^2/(4R^2)}} . \tag{4}
$$
Here subscript 2 denotes the state just after the second flash. The strictly inward speed only increases in magnitude. This is a deadline for launching an escaping outward flash in the specified future exterior. A local trapped-surface criterion in a general dynamical spacetime would require separate analysis.

## 4. Spending the reserve

Once the second impulse has loaded $q_2$, emit when $(\theta-q_2)/\Omega$ first reaches a prescribed positive delay. Stipulate an outward null daughter and an inward timelike remnant of rest mass $`\mu<m`$ chosen from the recorded interval. The comparator and split are local matter rules. No time-dependent force from outside is prescribed. A smooth decision rule constant over both allowed input bands would give the same two mass choices.

Use local four-momentum conservation at this vertex as in [Nakao, Yoo and Harada, §IV and equation 30](https://arxiv.org/pdf/1809.00124#page=12). Let $U,n$ be the incident timelike tangent and outward unit normal. With $\cosh\psi=(m^2+\mu^2)/(2m\mu)$, $\sinh\psi=(m^2-\mu^2)/(2m\mu)$,

```math
 mU=\mu(\cosh\psi\, U-\sinh\psi\, n)+P(U+n),\qquad
 P=\frac{m^2-\mu^2}{2m}.
```

In the common inner region $A_2$, $`s'=\cosh\psi\,s-\sinh\psi\,\beta_A`$ and $`\beta_A'=\cosh\psi\,\beta_A-\sinh\psi\,s`$. The new intermediate Schwarzschild mass is $B'=A_2+\mu\beta_A'-\mu^2/(2R)$. Substitution gives the mass of the escaping pulse as measured at infinity,
$$
 \boxed{W_\infty=B_f-B'=P(\beta_B+s)=P\frac{1-2B_f/R}{K}.} \tag{5}
$$
The exterior retarded-coordinate derivative matches the change of tangent since $\beta_{B'}'+s'=(\mu/m)(\beta_B+s)$. The emitted pulse carries positive energy and escapes for $R>2B_f$ with no subsequent infall. At fixed expenditure and equal proper delay, $W_\infty$ is smaller after the heavier first flash. As the deadline approaches, the transmitted energy tends to zero despite a finite rest-mass expenditure. After the split, (4) with the remnant's new $B',\mu,E'$ gives its time to the new exterior marginal sphere.

The clock, messages and reserve thereby contribute to the geometry. The vertex law describes a zero-duration decay allowed by matching and conservation. A microscopic emitter, the manufacture of the initial clock and the dynamics of a macroscopic recipient of the reply are still outside this model.

## 5. An explicit message and two failed controls

Choose $m=1$, a flat initial interior, pre-arrival exterior mass one, $R_0=10$ and the falling branch. Thus $K_0=0.95+\sqrt{0.1025}$. The pulses increase exterior mass by 0.15 then 0.85, or by 0.85 then 0.15. Both are initially prescribed incoming data with total finite mass at infinity $B_f=2$. Their advanced separation is six. A normal reply is set for one proper time unit after the second flash.

| Quantity | Light first | Heavy first |
|---|---:|---:|
| Radius at second arrival | 7.169443 | 6.320741 |
| Local elapsed time between arrivals | 7.764595 | 7.986293 |
| Time left to launch after second arrival | 5.219521 | 3.473545 |
| Radius at normal reply | 6.658284 | 5.721904 |
| Reply energy for the same mass expenditure 0.10 | 0.028059 | 0.019711 |
| Reply energy with feedback | 0.028059 | 0.037348 |

The measured contrast is about 0.22170 against the lower bound 0.12653 in (3). Set the threshold at 7.875. Use 0.10 of the reserve below the threshold and 0.20 above it. At infinity a threshold of 0.031 on the escaping energy then recovers the selected bit.

The [calculation](../../collection/Inside-Experiment/shell.py) checks the example in two ways. It integrates (1) and the proper-time equations, verifies the two junctions and four-momentum split, and independently bounds the decision with integer interval arithmetic. In the latter calculation use mass $m=1$ and fixed-point scale $10^{16}$. In each radial cell enclose $\beta_B=E-1/(2R)$, inward speed $u_s=\sqrt{\beta_B^2-1+2B/R}$ and $K=\beta_B+u_s$ by outward rounding, including an integer square root. Sum cellwise bounds on $dR/u_s$ and $dR/(K u_s)$ in 20,000 cells. Bracket the second radius by testing the advanced gap at the two bracket endpoints. Propagate its interval through (2), then (4) and the finite-delay flight to (5). The resulting enclosures are

| Certified interval | Light first | Heavy first |
|---|---:|---:|
| Gap in proper time | [7.763, 7.766] | [7.985, 7.988] |
| Remaining time before a reply | [5.218, 5.221] | [3.472, 3.475] |
| Reply energy with feedback and delay anywhere in [0.9, 1.1] | [0.027373, 0.028769] | [0.035632, 0.038985] |

Even with an absolute gap error of 0.10 the detector chooses the intended branch. The energy bands allow a further absolute read error of 0.002 at infinity. These are robustness margins under the stated classical input model. They do not represent measured laboratory noise.

* Omit gravitational energy transfer at the first heavy crossing. Carrying the external mass jump unchanged across the reader misses 0.06692 in the inner mass relation. Requiring continuous $K$ then violates the timelike junction.
* Wait four units after the second arrival. The light-first pulse can still be reported, while the heavy-first case has passed its escape deadline. This failure occurs despite the longer earlier clock reading in the latter case.

**Finite width check.** In [the output](../../collection/Inside-Experiment/shell.txt), each marker rises as $3z^2-2z^3$ on its own interval with local fractional time $`0<z<1`$, clamped outside. The two leading edges remain separated by six. The record is now the difference between two weighted averages of proper time using $dN_j$. Since the history difference of elapsed times increases during the two pulses, the contrast stays positive for these common nonoverlapping markers. At widths 0.2, 0.02 and 0.002 the numerical contrasts are 0.224324, 0.221958 and 0.221724. These runs test reception and sampling at finite width. The certified reply margins above are for the impulsive input.

The two histories can be distinguished through gravity at equal total incoming energy. They need not be distinguishable only by this memory, since radius and inward velocity also carry evidence. The model shows how one particular recording rule controls a physical answer within an escape deadline. It assumes spherical symmetry, Einstein gravity, freely specified ingoing null matter, ideal clocks and a local decay rule. No universal necessity of observers, unique selection of a field law or access to subjective experience follows.

## 6. A separate selection test using two crossing beams

The spherical calculation assumed Einstein gravity. Now return to the **plane-symmetric law family** of [Selection](Selection.md) without putting Einstein gravity in by hand. There is a second route to its linear mass law. One can ask whether arbitrarily thin pulses of fixed, small integrated energy admit a crossing with **no finite residual boost on a shrinking loop**. A nonlinear law in that family generally predicts just such a boost. This is an independent regularity test, requiring a regime of high peak intensity.

### Smooth local problem and branch control

Use the zero material density limit of [Selection](Selection.md), two separately conserved positive null beams, and a regular connected branch with smooth $m(X)$, $h=1/(2m')>0$, $f=3hm-X$. Here $m$ denotes the mass function of that note and no longer the spherical reader mass. Write

```math
 ds^2=-e^{2\phi}du\,dv+r^2(dx_1^2+dx_2^2),\quad A=r_u,\quad D=r_v,\quad
 X=4e^{-2\phi}AD/r^2,\quad T_{uu}=p(u)/r^2,\quad T_{vv}=q(v)/r^2.
```

The two-dimensional radial base has sectional curvature $4e^{-2\phi}\phi_{uv}$. The product of the two fluxes in any orthonormal frame of the base is $e^{-4\phi}p q/r^4$. From equations (1) and (4) of [Selection](Selection.md),

```math
\begin{aligned}
 r_{uv}&=-e^{2\phi}r f/2=:H,\\
 \phi_{uv}&=e^{2\phi}\big[-f+2(X+f)f'\big]/4
                -2 h h' e^{-2\phi} p q/r^4,\\
 C_u&=r_{uu}-2\phi_u A+h p/r=0,\qquad
 C_v=r_{vv}-2\phi_v D+h q/r=0 .
\end{aligned} \tag{6}
```

Primes here are derivatives in $X$. The constraints propagate. In fact differentiating the first constraint in $v$ and using $2hf'-2(X+f)h'=h$ gives
$$
 \partial_v C_u=-2D f' C_u/r+4e^{-2\phi}A h'p C_v/r^3,
$$
with the other equation obtained by interchanging $u,v$ and $A,D$ and $p,q$. The pair has the zero solution for zero constraints on the initial edges, uniquely by the integral equations.

Take the square $0\le u,v\le\epsilon$ with $\phi=0$ on the two incoming edges, and initial corner $r_0>0,A_0,D_0$ with $X_0\ne0$. Specify smooth nonnegative interior pulses of integrals $P,Q$, independent of $\epsilon$. On the axes integrate the corresponding constraint and the transverse derivative from $H$. The fields remain in a compact neighborhood of the initial state for all sufficiently small $\epsilon,P,Q$, independently of the peak intensities. To check this, first bound coefficients in that neighborhood. The edge equations give $O(P+\epsilon)$ and $O(Q+\epsilon)$ changes in derivatives. In the square use the double integrals of the first two equations and the one-sided integrals of $A_v=D_u=H$. The bounds are
$$
 r-r_0=O(\epsilon),\qquad A-A_0=O(P+\epsilon),\qquad
 D-D_0=O(Q+\epsilon),\qquad \phi=O(\epsilon^2+PQ).
$$
The right-hand sides are uniformly Lipschitz on the neighborhood after the factors $p q$ are separated out. The integral iteration in $r,A,D,\phi$ maps a small closed ball into itself and has contraction constant at most $C(\epsilon+\epsilon^2+PQ)$. The compatible axis data and differentiation give $A=r_u,D=r_v$. This also supplies local existence without uniform bounds on derivatives of the pulses. For each fixed smooth pair the characteristic equations give the differentiability needed in the constraint check.

### Corner boost and exact limit

For any field let $\Delta_\square$ denote final corner minus the two side corners plus initial corner. The boost connection of an orthonormal base frame is, up to orientation, $`\phi_u\,du-\phi_v\,dv`$. Parallel transport around the rectangle therefore has signed rapidity $\pm2\Delta_\square\phi$. Equivalently, independent reparametrizations of $u,v$ add separated terms to $\phi$ that cancel in this difference. No coordinate jump by itself is being interpreted as a physical boost.

Integrating (6) gives

```math
 \Delta_\square\phi=
 -\frac{2h(X_0)h'(X_0)}{r_0^4}\,P Q+
 O\big((P+Q+\epsilon)PQ+\epsilon^2\big). \tag{7}
```

For $h'(X_0)\ne0$, take fixed $P,Q>0$ sufficiently small and then let $\epsilon$ tend to zero. The absolute boost stays strictly positive. For constant $h$ it tends to zero. This comparison does not multiply distributions. It integrates the smooth equations before passing to a limit.

There is also an exact finite-fluence formula on this small-data branch. Set $\mathcal W'(X)=1/(Xh(X))$. Using (6) gives
$$
 \partial_u\mathcal W(X)=-\frac{p}{r A}
       +\frac{H/D-2A/r}{h}.
$$
The second term is bounded. In the first term replace $r,A$ by $r_0,A(u,0)$ at integrated error $O(\epsilon)$ since $A_v=H$. The difference of the two horizontal integrals consequently tends to zero. Along the bottom edge $D=D_0+O(\epsilon)$ and $A_u=-hp/r$. Thus $`m(X)_u=-2 Dp/r^3+O(1)`$ there. Interchange directions for the other edge. Writing $X_{ij}$ for the limiting curvatures at $(i\epsilon,j\epsilon)$, one obtains

```math
\begin{aligned}
 m(X_{10})&=m(X_{00})-2 D_0 P/r_0^3,\\
 m(X_{01})&=m(X_{00})-2 A_0 Q/r_0^3,\\
 \mathcal W(X_{11})&=\mathcal W(X_{10})+\mathcal W(X_{01})-\mathcal W(X_{00}),\\
 \lim_{\epsilon\downarrow0}\Delta_\square\phi
 &=-\tfrac12\log\left(\frac{X_{11}X_{00}}{X_{10}X_{01}}\right).
\end{aligned} \tag{8}
```

All limits exist by local invertibility of $m,\mathcal W$ and the nonzero bounds on both radius derivatives. The final equality uses $A(\epsilon,\epsilon)-A(\epsilon,0)=O(\epsilon)$ and the corresponding vertical-edge relation for $D$. For constant $h$, $\mathcal W$ is proportional to $\log|X|$ and $X_{11}X_{00}=X_{10}X_{01}$. This result is for the plane reduction. The usual GR relation for crossing spherical null shells is discussed by [Jezierski](https://arxiv.org/abs/gr-qc/0406084).

**Conditional selection.** Suppose that every such crossing has vanishing boost around the shrinking square. This would follow, for example, from a uniformly regular continuous metric limit with no corner defect in the normalized double-null chart. Equation (7) forces $h'=0$ throughout the accessible regular branch, extending through $X=0$ by continuity. The mass function must be affine and [Selection](Selection.md) then recovers its Einstein branch. This replaces a local additivity postulate with a statement about the existence of ordinary thin-shell crossings. The new condition is additional physics. A cutoff on peak intensities, a finite limiting boost, or a constitutive law that ceases to apply below some width could evade it.

**Numerical check.** For $m=X+\alpha X^2$ take $r_0=1,A_0=0.2,D_0=0.1,P=0.04,Q=0.03$. Equation (8) uses $\mathcal W=2\log|X|+4\alpha X$. The [script](../../collection/Inside-Experiment/shell.py) separately integrates (6) by a characteristic midpoint method with smooth interior polynomial shapes on the open pulses and four fixed-point corrections per cell. At $\alpha=0$ the corner difference falls from about $6.92\times10^{-6}$ at width 0.02 to $4.47\times10^{-10}$ at width 0.00016. At $\alpha=3$ it tends instead to $0.0012067471$ in (8), or about $0.00241349$ in boost magnitude. The calculation repeats the smallest width at twice the resolution and reverses an asymmetric pulse. These are numerical checks of the limit and retain the plane model's assumptions. No such boost has been observed here.
