# Two clocks at the first encounter

**R268 · Mathematical draft · Daniel John Murray**

[Guide](README.md) · [Single phase](Shell.md) · [Bounded exposure theorem](Parity.md) · [Contour argument](Contact.md) · [Numerical results](meeting.txt)

## 1 · When a long journey erases a clock

Send two signals toward one another in the model of [Parity §3](Parity.md). Keep the first tick at which they are on the same or neighbouring sites. Even if the clock on each signal is running too quickly to see in coarse bins, can the observer recover **both** clocks from one record per encounter?

Yes in the limit specified below. At the wide detector raw signs become fair for fast clocks, even for two perfectly matched preparations. Comparing each sign with its expected phase restores a correlation. A detector that only accepts coincidences still reports perfect agreement between signs, at a cost of half the events when at least one runs fast.

This result retains a changing preparation as distance grows. The [fixed-walk theorem](Shell.md) treats a free carrier measured once. Its proof alone does not cover first contact.

## 2 · The law including fast clocks

Use two independent unpolarized point launches at $-L,+L$, with $p_{i,L}\to0$, $c_{i,L}\to c_i\in(0,1)$. Take the exact angles $M_{i,L}$ from [Shell §2](Shell.md), allowing $d=0$ and then $M=0$. Let $H_{i,L}=2L M_{i,L}\to H_i$ in $[0,\infty]$. For finite $H_i$ this is the same limiting calibration as $2L d_{i,L}/\sqrt{1-c_{i,L}^2}$, since $M/d\to 1/\sqrt{1-c_i^2}$ along nonzero values. They need not differ by a vanishing amount when they diverge.

Use $t,m=x_2(t)$ as the tag with $`g=x_2-x_1\in\{0,1\}`$, $\tau=t/L$, $X=m/L$, $u=(X+1)/\tau$, $v=(X-1)/\tau$. Keep both signs $b_i=(-1)^{t+x_i(t)-x_i(0)}$. With $u_1=u,u_2=v$ set

$$
\theta_i=2t A_{M_{i,L}}(u_i)\pmod{2\pi}.
$$

Use arbitrary bounded phase conventions outside a closed speed interval strictly containing the individual limiting band inside $(-1,1)$. Using $x_1$ instead of $m$ for the first velocity changes the phase by $o(1)$ on that interval since $`A'_M=-P_M=O(M)`$.

**Joint law.** Start with the unnormalized measure from [Meet](Meet.md)

```math
dP=\mathbf 1_{u>v}\frac{2(u-v)}{(1+u)(1-v)}\mu_{c_1}(du)\mu_{c_2}(dv),\qquad
\mu_c(du)=\frac{\sqrt{1-c^2}\,du}{\pi(1-u^2)\sqrt{c^2-u^2}}
```

on the indicated open bands. At each velocity pair set $\tau=2/(u-v)$, $X=(u+v)/(u-v)$. For finite $H_i$ use $\theta_i=H_i\tau\sqrt{1-u_i^2}$ modulo one turn. For every infinite $H_i$ use an independent uniform angle. For signs $\beta_i=\pm1$ weight the result by

$$
\prod_{i=1}^2 \frac{1+\beta_i\cos\theta_i}{2}.
$$

This is the weak limit for the wide detector. For a separate experiment monitoring only the same site, keep just the terms with equal signs. The latter permits crossings and later returns. The two experiments need not agree even on equal-sign counts at finite $L$. These are finite unnormalized measures, including convergence of total masses and any fixed positive scaled deadline. A finite cycle suffices up to such a deadline if it is longer than $2L+2t_{\max}+2$.

When both clocks run fast, each matched score $b_i\cos\theta_i$ has mean $1/2$ among hits. Their product has mean $1/4$, for **either detector**. The two signs have zero correlation at the wide detector and perfect correlation at the coincidence detector. These facts follow by integrating the displayed law with respect to both uniform angles. Conditioning requires positive limiting hit mass. With just one fast clock, coincidence selection can bias its sign. When the other clock never breaks parity, every coincidence has two positive signs.

## 3 · Why the phase survives monitoring

The proof needs a stronger estimate than convergence in fixed velocity bins. For each sign pair we first establish that bounded test functions $F_L(\tau,X)$, smooth with gradient $o(L)$ on each retained compact interior patch, give the same integral up to $o(1)$ as

```math
\int F_L(\tau,X)\prod_{i=1}^2
\frac{1+\beta_i\cos(2L\tau A_{M_{i,L}}(u_i))}{2}\,dP .
```

For the vertex detector use this expression only for equal signs, with zero for unequal signs. We require a uniform bound on the tests and allow arbitrary bounded extensions away from the retained region. Continuous fixed tests follow by approximation. A discontinuous deadline can be inserted last after weak convergence, because the limiting measures are dominated by the unmarked wide law and its time marginal has no atoms. Finite same-site records can occur later than a wide detector would allow.

### First remove only negligible spectral mass

Use the two independent stay-sign companions of [Parity §4](Parity.md) and project by their four characters onto the desired sign pair. This gives arrays on the **whole** tag lattice with zeros at excluded tags. No subsampling followed by another parity projection is needed. The legal gap is fixed by $(-1)^g=\beta_1\beta_2$.

In total momentum $p_{\rm tot}$ and negative temporal frequency $\vartheta$ the return inverse, residue expansion and cutoff estimate of [Contact §§3–5](Contact.md) apply to each companion. Those steps only require convergence of the finite Laurent matrices and their derivatives, the regular unperturbed poles and the contraction of the detection map. They do not need the bounded-exposure Taylor expansion used later in that proof. Thus at arbitrarily small limiting mean-square cost we may use smooth cutoffs to compact regular patches. Remove also the images of single-band velocity extrema, which carry zero free spectral weight. One can do so by the same polynomial domination estimate. Errors in any bounded weighted probability are controlled by Cauchy–Schwarz and Parseval, even for moving weights.

On these patches there are two inward representatives of a single unperturbed root. At a fixed gap each has a smooth limiting coefficient equal to **half** the unperturbed vertex amplitude coefficient, with the additional factor $e^{ik_1 g}$ on the first representative and $(-1)^g e^{ik_1 g}$ on the other. Indeed the two residues at zero stay have equal projectors and Jacobians, and the limiting return inverse has identical diagonal blocks at both gaps. Use the exact perturbed phases and replace only the smooth coefficients by their limits. This costs $o(1)$ in mean square. The opposite representative is obtained by the simultaneous momentum shift by $\pi,-\pi$ and exchanging both companions. The launch factor is unchanged for integer $L$.

### Invert before expanding

Invert to $(t,m)$. At an inward root the phase divided by $L$ is

$$
(p_{\rm tot}-2k_1)-X p_{\rm tot}-\tau\vartheta
=\tau[(\omega_1-u k_1)+(\omega_2-v k_2)] .
$$

Here $k_2=p_{\rm tot}-k_1$ and $\vartheta=-(\omega_1+\omega_2)$ modulo $2\pi$. The coordinate map has nonzero Jacobian $|u-v|$ at the stationary point. Thus the two stationary equations separate exactly. The Hessian in the momenta is diagonal with entries $\tau\omega_i''$, both nonzero on the retained patches. On a local stationary branch, coefficients, inverse Hessian determinants and stationary phase signatures approach the same limits for all four companion choices. The actions themselves must be kept exact.

For one carrier changing the stay sign replaces $M$ by $-M$ and leaves $B$ unchanged. By [Shell §5](Shell.md), on a stationary branch its action is a common term plus $\epsilon_i\sigma_i A_{M_i}(u_i)$ where $\epsilon_i$ selects the companion and $\sigma_i=\pm1$ selects the band. Integral multiples of $2\pi$ in frequency and momentum have no effect at the integer tag. This identity has no remainder involving $L d_i^2$ or $L d_i^3$.

The simultaneous lift reverses both band signs. Projecting onto the characters in the first paragraph multiplies the first representative by one cosine $\cos(t A_{M_i})$ for each plus sign and one $i\sigma_i\sin(t A_{M_i})$ for each minus. Projection of the other representative gives the same multiplier times $(-1)^g\beta_1\beta_2$. The two halves therefore add exactly at leading order on the allowed gap. The remaining $e^{ik_1g}$ has modulus one. Squaring each stationary branch gives the factors stated above.

### No missing interference between distinct stationary branches

For precision, use a finite smooth partition of the regular spectral cutoff into sufficiently small coordinate charts. The two-dimensional stationary expansion just used has leading order $L^{-1}$ per amplitude and uniform remainder $O(L^{-2})$ on compact scaled tag regions. It follows by applying the one-dimensional quadratic change of variables in each momentum, with the smooth cutoff and Jacobian in the amplitude. Fourier inversion of the resulting compact amplitude against the two quadratic kernels gives the remainder exactly as in [Fixed §4](Fixed.md), with two Fourier variables. Outside an enlarged compact tag region the phase has gradient bounded below by a constant times $1+|(\tau,X)|$ in the original frequency variables. Repeated integration by parts there gives summable squared tails uniformly as $L$ grows.

If two charts capture the same stationary point, add their coefficients before squaring. Distinct limiting stationary branches have different frequency pairs modulo $2\pi$ because the regular inward root at fixed frequency is unique up to the simultaneous lift. That lift was already combined above. After local subdivision, at least one component of the difference of tag gradients stays separated from $2\pi\mathbb Z$. The gradients of the common actions are the negatives of the limiting frequencies up to uniformly vanishing perturbations. In that coordinate the sum of cross terms tends to zero by lattice summation by parts. Indeed the inverse difference factor has bounded variation per line of tags, and all other factors have variation $o(L)$ per line, including the moving tests and the sine and cosine factors since $M_i\to0$. There are $O(L)$ such lines with overall weight $L^{-2}$. This argument applies on the whole integer lattice used by the sign projection.

For the diagonal terms, Riemann replacement costs $o(1)$ by the same first derivative bounds. The smooth limiting density before the sign factors is exactly the unperturbed diagonal density. With the same spectral cutoff this is the pushforward of the squared cutoff times the [Meet §§3–4](Meet.md) spectral weight, by the unperturbed characteristic function calculation, or by the stationary Jacobian. In particular the density is identified for all fixed smooth tests before multiplying by the bounded moving factors. Removing the cutoff costs arbitrarily little on both sides. This proves the moving-test estimate.

## 4 · No synchronization exception

For a Fourier harmonic of the two fast angles with at least one nonzero fast coefficient, divide its phase by the largest $H_{i,L}$ among the fast indices actually used. Along subsequences the ratios converge. On compact inward velocity charts the normalized phase and its derivatives converge to

$$
\frac{2[A\sqrt{1-u^2}+D\sqrt{1-v^2}]}{u-v},
$$

where at least one constant is nonzero. This function cannot be constant on any open patch. Multiplication by $u-v$ would give an affine function, but the second derivative of each square root is strictly negative. The critical set of a nonconstant analytic function on the domain has area zero. On compact subsets off that set one derivative is bounded away from zero locally. Integration by parts against smooth weights gives a vanishing integral, then absolute continuity of $P$ removes the cutoffs. Since this works on every such subsequence all nontrivial fast harmonics vanish. Finite angles converge smoothly away from the cutoffs. Applying Fourier approximation to the moving-test estimate, including the two sign factors, proves the joint law. No incommensurability of the two exposures is required.

This proof uses a two-dimensional velocity density. Preparing a sharp curve or a single ray could prevent averaging. Nor does the proof cover a **fixed positive** stay in the monitored problem. There the detector return matrix need not approach two identical blocks.

## 5 · A deliberately short numerical check

The [direct evolution](meeting.py) uses $c_1=0.6,c_2=0.8$, $p_1=0.21/\sqrt L,p_2=0.17/\sqrt L$, $\chi_1=\chi_2=0$, with deadline $3L$. It checks short arrays against a path calculation and accounts for all surviving probability. The [log](meeting.txt) gives probability per launch in the mass column and conditional means elsewhere.

| Detector | Separation parameter | Hit mass | Mean sign product | First matched | Second matched | Matched product |
|---|---:|---:|---:|---:|---:|---:|
| Wide | 48 | 0.20987 | −0.07095 | 0.44082 | 0.44547 | 0.20152 |
| Wide | limit | 0.20510 | 0 | 0.5 | 0.5 | 0.25 |
| Same site | 48 | 0.12155 | 1 | 0.44179 | 0.43868 | 0.22333 |
| Same site | limit | 0.10255 | 1 | 0.5 | 0.5 | 0.25 |

The same-site capture probability at $L=48$ is about 19% above the limit. Several scores vary nonmonotonically. These examples check definitions and show finite discrepancies. They give no convergence rate or experimental confirmation.
