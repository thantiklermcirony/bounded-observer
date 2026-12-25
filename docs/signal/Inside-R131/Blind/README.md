[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Blind/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# When a nearly dark line changes the answer

**Daniel John Murray · Bounded Observer R131 · 25 December 2026 · Conditional result**

[Exact calculations](../../../../papers/signal-2026-12-25/Inside-R131/Blind/check.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R131/Blind/check.txt) · [Lean steps](../../../../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R131/Blind/Blind-log.txt)

A dial can return to the right mark at exactly the right setting while the observer has lost the line they meant to follow. In a two-channel version of R130, an arbitrarily small mixing changes the tracked displacement by almost half the original displacement or more. Every experiment with a fixed time budget becomes unable to distinguish the two cases reliably. This remains true with feedback and a perfect detector.

For a **specified** small mixing $s>0$ we also give a positive result. In the class of experiments with modest average exposure to the far wall, the required duration scales as $L/s$ in both directions. An explicit resonant test uses only the known carrier, the shape of the control and one yes-or-no readout. It does assume a time reference, spatial preparation and a coherent return measurement. A six-trial variant covers an entire interval of possible mixing strengths if a positive floor is supplied. These guarantees are specific to the stated family.

## 1. The cell

Use units with $\hbar=1$, $W\ge2^{20}$, $L=9W$, $P=W^4$, $b=1/2$. Write
$$
 f(r)=140(r/b)^3(1-r/b)^3/b
$$
on $[0,b]$, zero elsewhere. It has area one and maximum $35/8$. With Dirichlet walls at zero and $L$ take
$$
 H_s(t)=\frac{\partial_r^2}{4P}+2P I+t f(r)vv^T+f(L-r)ww^T ,
 \quad v=(1,0),\quad w=(s,\sqrt{1-s^2}).
$$
Here $t$ is the strength of the dial. Use $\tau$ for duration. The fixed far-wall load is the mirror of the near-wall control. Initially the only unknown in the binary comparison is whether $s$ is zero or has its specified positive value, $`0<s\le1/(100L)`$. In the zero case the second channel is exactly dark to the probe. At positive mixing both channels can contribute. This uses the same one-dimensional differential law and walls as the R130 model. No microscopic origin of these loads is assumed to follow from the observation law.

Choose a free line $E_0$ with $|E_0|<1$ and $k(E_0)L=n\pi$, where $k(E)=2P\sqrt{2-E/P}$. Such a line exists since $k(E)L$ changes by more than $\pi$ across this interval. Let $E_j$ denote the continuation to dial $j=1,2$ in the single channel with the left load alone. Below we establish
$$
 |L(E_j-E_0)-j|<0.01 .
$$

## 2. Exact matching at the center

Solve from one wall up to $L/2$ with near load $t$, initial value zero and derivative $`k_*=2P\sqrt2`$. Write the final pair of value and derivative divided by $`k_*`$ as $R_t(\sin\theta_t,\cos\theta_t)$, with angle lifted continuously from zero at the wall. Use the same notation for a reflected inward solution from the other end. Define
$$
 a=\theta_t-\theta_0,\quad d=\theta_1-\theta_0,\quad
 X=\sin(\theta_t+\theta_0),\quad Y=\sin(\theta_1+\theta_0),
 \quad Z=\sin(2\theta_0),\quad V=\sin(\theta_t+\theta_1).
$$
All angles refer to the same energy. For a scalar match the sum of the inward angles is a multiple of $\pi$ because the two derivatives point in opposite directions.

Test each left channel against the right directions perpendicular and parallel to $w$. Absorbing nonzero radius factors into the two unknown amplitudes, the matching matrix and its determinant are

```math
 \begin{pmatrix}
 \sqrt{1-s^2}X & -sZ\\
 sV & \sqrt{1-s^2}Y
 \end{pmatrix},\qquad
 F=XY-s^2\sin a\sin d.
```

This follows from $VZ-XY=-\sin a\sin d$. In the band considered here $`0<d<\pi`$. Thus $Z,Y$ cannot vanish together. At positive $s$ the second column never vanishes. No eigenspace can contain a vector with zero first amplitude. Every eigenvalue in the band is simple and bright, including at $t=0$.

### The branch changes while calibration stays the same

At $E_0$ one has $2\theta_0=n\pi$, so $F=(1-s^2)\sin a\sin d$. The first return here occurs exactly when $a=\pi$, independently of $s$. The angle increases strictly with the applied load by the Wronskian identity and reaches $\pi$ in its increment before $t=8$. For this last estimate at $E_0$ the bounds of section 3 apply also at $t=8$.

Now restrict $`0<t\le2`$. At $E_0$ the determinant is positive. At $E_1$ it is strictly negative for $s>0$ because $Y=0$ and both angle increments lie in $(0,\pi)$. The initial bright root at $t=0$ is $E_0$. It rises strictly by the positive expectation of $fvv^T$ in a normalized bright eigenstate. It cannot reach either endpoint again on this dial range. Hence the same analytic branch $E_s(t)$ remains below $E_1$. At $s=0$ following only the bright channel leads to $E_2$ at the end, straight through a dark crossing. Consequently
$$
 L(E_2-E_s(2))>0.98 .
$$
The difference is of order one in **scaled** units. In absolute energy it is tiny. The branch assignment is discontinuous at exact decoupling. No discontinuity of an ordered eigenvalue is required.

The auxiliary gap used for reconstruction also changes. At $r=b$ impose on the unprobed remainder the first-channel boundary line defined by the free solution at $E_0$ and retain the entire second channel. This is R130's self-adjoint rotated boundary problem. At $s=0$ the second-channel eigenvalue $E_1$ is dark. No first-channel pole intervenes from just above $E_0$ through $E_2$. Indeed the remainder angle increases with energy and its increment along the matched line stays below the near-wall increment at fixed $E_0$, which is less than $\pi$ up to dial 2. The signs follow by the same Wronskian calculation as below using a right inward solution and reversing its flux.

For $s>0$ the bounded perturbation has norm $(35/8)s$, also on this remainder. Thus the ordered eigenvalue starting at $E_1$ moves by at most $0.04375/L$ by the variational principle. It is still between $E_0$ and $E_2$. It has nonzero active trace since otherwise extension by zero in that probe channel would give a dark eigenfunction of the full cell. A coupled pole now lies in the interval the unperturbed observer might claim was empty. The true positive-mixing branch respects its own shorter gap.

## 3. Quantitative scalar bounds

Here are details permitting large carrier frequencies without numerically subtracting phases. Write $\beta=1/\sqrt2$ and $K=2P\sqrt{2+(tf-E)/P}$. For $|E|\le5$, $0\le t\le8$ the scalar solution satisfies $y''+K^2 y=0$. On every prefix through $L$ for a left-only load, the pair $`(y,y'/k_*)`$ differs from $(\sin\int K,\cos\int K)$ in norm by at most $100/P$.

To verify this estimate scale both entries by $`(K/k_*)^{1/2}`$ and its reciprocal respectively. The new equation has a rotation generator of speed $K$ and a diagonal perturbation with entries $\pm K'/(2K)$. Writing $m=1+(tf-E)/(2P)$ gives $K'/(2K)=m'/(4m)$. Its absolute integral is at most $35/(4\cdot0.99P)<9/P$ by total variation of the single bump. Removing the rotation and integrating in order gives a norm defect below $10/P$ by the geometric series. Each endpoint scaling or inverse differs from the identity by less than $30/P$. Multiplying bounds proves the claim.

The lifted angle error is below $200/P$ by the tangent bound on the displacement from a unit vector. Taylor expansion of $K$ in $tf$ about zero gives, with $A(r)=\int_0^r f$,
$$
 \left|\int_0^r K-k(E)r-\beta t A(r)\right|\le 2000/P.
$$
Indeed the derivative in $tf$ differs from $\beta$ at zero by less than $5/P$, and the second derivative has magnitude below $1/P$. The correction is confined to width $1/2$. Thus uniformly
$$
 |\theta_t-k(E)L/2-\beta t|\le3000/P .
$$
This gives $`0.706<d<0.709`$ and $0.64<\sin d<0.66$. For $`0<t\le2`$ the upper bound on $a$ is below $\pi$, and positivity follows from strict increase in $t$.

Write $\ell=L/2$. The Wronskian identity from differentiating the scalar equation and integrating gives
$$
 -\partial_E\theta_t=\frac{\int_0^\ell y^2}{\beta R_t^2},\qquad
 \partial_t\theta_t=\frac{\int_0^\ell f y^2}{\beta R_t^2}.
$$
On the free part of an interval of length $\ell$ or $L$, the integral of the squared sine differs from half the free length by at most $1/(2k(E))$. Bounding the short loaded piece by its length times the maximum squared amplitude and using the pair error shows that the scalar squared norm divided by the full interval length is between $0.499$ and $0.501$. In particular for $t=0,1,2$,
$$
 0.70L<-\partial_E(\theta_t+\theta_0)<0.72L .
$$

Each scalar root $E_j$ solves $\theta_j+\theta_0=n\pi$. Monotonicity and the phase estimate put it within $3/L$ above $E_0$, also for intermediate loads. Then
$$
 |(k(E_j)-k(E_0))L+\beta j|<6001/P.
$$
Using $|k'+\beta|<5/P$ establishes the stated displacement bounds.

For later use a normalized two-component eigenstate of the full cell in this band has pointwise squared norm at most $3/L$ when both loads are unity. On the central free interval write it as $C\cos(kr)+D\sin(kr)$ with vector coefficients. Integrating the squares and cross term bounds its mass below by $`0.49L(\|C\|^2+\|D\|^2)`$. In either loaded segment rotate to its fixed internal basis. The prefix transfer estimate works in both directions for any starting pair by the same norm proof. The free pair has squared norm at most $`(1+30/P)(\|C\|^2+\|D\|^2)`$. Thus the pointwise squared amplitude anywhere is bounded by $`1.01(\|C\|^2+\|D\|^2)`$.

### How weak does the continued line get?

At dial 2 and energy $E=E_s(2)$ the angle for $X$ differs from $n\pi$ in magnitude by at least $0.70\cdot0.98$ and at most $0.72\cdot2.01$. Thus $|X|>0.63$ by monotonicity of sine on this range and its cubic lower bound. Likewise $|Y|\ge0.63L(E_1-E)$ since the corresponding displacement is at most $0.72\cdot1.01$. The matching determinant gives $|XY|\le s^2$. In particular

```math
 0<L(E_1-E_s(2))<3s^2 .
```

The first row of the matching matrix bounds the first-channel center amplitude by $s/(\sqrt{1-s^2}|X|)<1.6s$ times the second-channel amplitude. The total squared radius of the center pair is at most $2.1/L$ by the free-interval bound, which also holds at dial 2. Propagation back to the left bump in the first channel costs a factor below $1.01$ in squared norm. Conclude from the eigenvalue derivative that

```math
 0<E_s'(2)=\langle f(r)vv^T\rangle<6s^2/L .
```

For a unit normalized input supported at the probe in channel $v$, the line weight is also below $6bs^2/L$ by Cauchy–Schwarz. A nearly invisible continuation can pass extremely close to the original spectator line even while the strongest observed peak looks as though it continued straight through.

## 4. What no experiment with a fixed budget can certify

Let both runs start in the same state, use the same instructions and interact with the candidate Hamiltonian for duration at most $T$. Permit ancillary systems, common additional controls, adaptive measurements and common noise. Assume all these operations can use only the accessible record and the same external resources, with no oracle for a spectral projector, an exact eigenstate of the unknown operator or its identity. The bound concerns time-evolution access. Use one system at a time, or charge parallel uses by summed durations.

Purify the preparation, retain all measurement records coherently and control later operations on those records. Each measurement can be represented by the same isometry in the two runs, preserving the overlap. Discarding a record cannot improve discrimination. Write $z$ for the real part of the final joint-state overlap, $D_{\rm TV}$ for total variation of the reported distributions and

```math
 R_i(\tau)=\langle f(L-r)I\rangle_i,\qquad
 B=\tfrac12\int_0^T(R_0+R_s)\,d\tau .
```

Count only active evolution for a controlled call. The difference of the two rank-one internal projectors has square $s^2 I$. Differentiating the interaction-picture overlap cancels every common Hamiltonian. Cauchy–Schwarz gives

```math
 1-z\le s\int_0^T\sqrt{R_0R_s}\,d\tau\le s B,\qquad
 D_{\rm TV}^2\le 1-z^2\le2s B.
```

For the middle measurement step, diagonalize the difference of the two pure-state projections in their two-dimensional span. Its positive eigenvalue is the square root of one minus the squared overlap modulus, bounding every event difference. Separately one obtains $D_{\rm TV}\le(35/8)s T$ by integrating the difference of the two state vectors in the common interaction picture.

If $B\le5T/L$, separation $D_{\rm TV}\ge d_0$ requires
$$
 T\ge\frac{L d_0^2}{10s}.
$$
The exposure cap describes a class of readers. Concentrating amplitude at the far wall may defeat that cap. Even then the unconditional time bound rules out uniform certification. For example, if an observer ever reports an empty coupled gap $(E_0,E_2]$ with probability $p$ at zero mixing, it does so with probability at least $p-(35/8)sT$ in the nonempty case. Uniform false-certificate probability at most 5% forces $`p\le5\%`$ in this pair limit. A single nearly dark direction suffices.

## 5. A matching finite-time test under the exposure cap

Set the known dial to one. Prepare in channel $v$ the normalized function proportional to

```math
 \sin\!\left((n\pi/L-\beta/L)r+\beta A(r)\right).
```

Wait $T=\pi L/(2s)$ using the **specified alternative** $s$, and project back on the prepared state. No unknown eigendata appear in the instructions. The large carrier index, accurate dial, long coherence and a reference duration are substantial resources.

Let $\phi$ be the reference normalized line in channel $v$ at energy $E_1$ when $s=0$. The preparation differs from it by at most $\eta=30000/P$ in norm. Indeed the scalar transfer and phase estimates together with $|(k(E_1)-n\pi/L)L+\beta|<6001/P$ give unnormalized pointwise error at most $8200/P$. Normalize using the integral bound above. In particular $\eta<0.0001/\sqrt L$.

### Resolving the resonant pair

At unit dial the determinant factors as
$$
 (Y-s\sin d)(Y+s\sin d).
$$
For $|E-E_1|\le1/L$, the angle $\theta_1+\theta_0$ differs from $n\pi$ by at most $0.72$. Both factors are strictly monotone in the same direction since $|Y'|\ge0.70L\cos(0.72)$ and $s|d'|\le0.72sL$. Each changes sign once, on opposite sides of $E_1$, giving two eigenvalues $E_-,E_+$. Their angular displacements have magnitude $\arcsin(s\sin d)$ between $0.64s$ and $0.661s$. Consequently
$$
 0.87s < L|E_\pm-E_1| < 0.96s .
$$
In particular $|\cos((E_+-E_-)T/2)|<0.205$.

The involution $J$ reflecting $r\mapsto L-r$ and applying the internal matrix

```math
 \begin{pmatrix}s & \sqrt{1-s^2}\\ \sqrt{1-s^2} & -s\end{pmatrix}
```

commutes with this loaded Hamiltonian because it exchanges $v$ and $w$. The total spectral weight of $\phi$ outside the two lines is at most $\epsilon=14s^2L$. Indeed its squared residual at $E_1$ is at most $(35/8)(3/L)s^2$, and every other eigenvalue has distance at least $1/L$.

Since $|\langle\phi,J\phi\rangle|\le s$, each parity has weight at least $(1-s)/2>\epsilon$. Thus the two simple resonances have opposite parity and the difference of their weights in $\phi$ has magnitude at most $s+\epsilon$. The survival amplitude of $\phi$ is bounded by the absolute cosine plus the weight imbalance and the remaining weight. Using the trial state changes it by at most $2\eta$. Therefore
$$
 \Pr_s(\text{return})\le(0.205+s+2\epsilon+2\eta)^2<0.05,
 \qquad
 \Pr_0(\text{return})\ge(1-2\eta)^2.
$$
The tighter arithmetic in the replay puts the difference above 0.95 even allowing the preparation error. This gap concerns event probabilities. Additional errors of total variation at most $\delta$ per model reduce it by at most $2\delta$.

Finally the two-line component at any time has wall exposure at most $6/L$ by the eigenfunction bound and Cauchy–Schwarz. The remaining component contributes at most $\sqrt{(35/8)\epsilon}$ to the square root of exposure and the trial preparation costs another $\sqrt{35/8}\eta$. This bounds the alternative exposure by $7/L$. In the reference case the square root of exposure is bounded by $\sqrt{3/L}+\sqrt{35/8}\eta$. In fact one can improve $3/L$ in the reference estimate to $2.1/L$ by the same $1.01/0.49$ quotient, giving reference exposure below $3/L$. Thus the average cap holds. The lower and upper times agree in order under this cap.

### Removing knowledge of the particular alternative

One finite menu of durations covers **every** $s$ between a promised floor $s_{\min}>0$ and $s_{\max}=1/(100L)$. Use the same state and the same dial. Draw an integer $j$ uniformly from $0$ through $N-1$, where $N=\lceil16s_{\max}/s_{\min}\rceil$. Wait $jL/(2s_{\max})$ and test survival.

Write $\omega=(E_+-E_-)L/(4s_{\max})$. This lies between $0.435s/s_{\max}$ and $0.48s/s_{\max}$, giving $\sin\omega>0.4s_{\min}/s_{\max}$. A finite geometric sum gives
$$
 \frac1N\sum_{j=0}^{N-1}\cos^2(j\omega)
 \le\frac12+\frac{1}{2N\sin\omega}\le0.578125 .
$$
The additive error in amplitude $s+2\epsilon+2\eta$ is below 0.0001 throughout, so the mean survival probability in the positive case is below 0.58. Use six independent preparations, waits and readouts. The event that **all six return** has probability below $0.58^6<0.04$ in the positive case and above $(1-2\eta)^{12}>0.99$ at zero. No knowledge of the particular mixing is needed. Total duration for the six queries is below $48L/s_{\min}$, including the worst draw. The wall exposure bound holds for each duration. Testing the smallest promised alternative already forces order $L/s_{\min}$ within this exposure class. The proof charges evolution time and assumes fresh copies and common resets. It does not price their implementation.

## Scope

The constructions use a regular matrix potential, a tunable scalar channel and ordinary coherent propagation. They allow a fixed exactly dark sector in one comparison cell. An independently justified lower bound on mixing or on the visibility of every relevant level would change the certification problem. The ideal stationary calibration in R130 remains valid when its bright branch is supplied. This argument locates the extra information required to trust that branch with finite observations. It leaves open the construction of a suitable time reference within the constrained cell.

The [15 Lean statements](../../../../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean) check the matching and projector algebra, determinant signs and factorization, branch displacement implication, overlap budget, exposure and resonant bounds. The Wronskian calculation, phase control, spectral and measurement arguments are written proofs. The [replay](../../../../papers/signal-2026-12-25/Inside-R131/Blind/check.py) checks rational inequalities and a grid of exact rotation and branch identities. It does not simulate the full carrier or provide physical evidence.
