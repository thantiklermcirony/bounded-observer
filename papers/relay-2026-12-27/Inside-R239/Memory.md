# Which memories of a wave can a receiver discard?

**Daniel John Murray · The Bounded Observer · R239 · Analytical draft for review**

[Guide](README.md) · [Launch and causal recovery](Limits.md) · [Checks](memory.py) · [Transcript](memory.txt)

A point receiver measures the value of an incoming scalar wave against a supplied time coordinate. The field equation is known. The receiver wants to reconstruct the profile that would have passed it in the absence of the propagation tail.

**The entire past suffices. No fixed finite number of continuously updated real coordinates suffices for exact streaming on all smooth profiles.** Yet twelve ideal real coordinates suffice for a worst-case uniform error below $1.87\times10^{-10}$ times the profile amplitude on the stated interval. Both results apply to one and the same equation. Exact invertibility, memory dimension and practical precision are separate questions.

## 1 · The trace kernel

Use the directional launch of [Limits, section 3](Limits.md). The target is flat. The spacetime line element is $e^{2\sigma}(dt^2-dz^2)-t(d\xi_1^2+d\xi_2^2)$. For a massless scalar independent of the transverse coordinates, the conformal factor cancels from $\partial_t(t\Phi_t)-t\Phi_{zz}=0$. Put $`v=\sqrt t\,\Phi`$. Choose $`0<T<1`$ on a diamond without spatial wrapping and $p\in C_c^\infty(0,T)$ extended by zero. Then

```math
 v_{tt}-v_{zz}+\frac{v}{4t^2}=0,\qquad
 v(1,z)=p(-z),\qquad v_t(1,z)=p'(-z).
```

The receiver observes $Y(r)=v(1+r,0)$ at elapsed area time $0\le r\le T$. The same trace can be formed from $\Phi$ and the supplied $t$. The other fields, gravitational observables and spatial derivatives are unavailable to this decoder. Any global flux repair can be kept outside the tested diamond as in Limits.

For $t>a>0$ and axial separation $s$ define

```math
 w=\frac{s^2-(t-a)^2}{4ta},\qquad
 F(w)=\frac1\pi\int_0^1\frac{du}{\sqrt{u(1-u)(1-wu)}},\qquad
 R(t,a;s)=F(w).
```

This is the branch of $P_{-1/2}((t^2+a^2-s^2)/(2ta))$ regular at argument one. Only the displayed integral is needed. It is real analytic for $w<1$ by local differentiation or expansion under the integral. Near zero the binomial expansion and the beta integral give coefficients $c_j=(\binom{2j}{j}/4^j)^2$ of $w^j$. The recurrence $(j+1)^2c_{j+1}=(j+1/2)^2c_j$ gives

```math
 w(1-w)F''+(1-2w)F'-F/4=0
```

throughout $w<1$ by real analyticity. Now $t^2(w_t^2-w_s^2)=w^2-w$ and $t^2(w_{tt}-w_{ss})=2w-1$. Substitution proves the wave equation for $R$ in the interior. On both characteristics $s=\pm(t-a)$ its value is one.

Consequently $`\tfrac12\mathbf1_{|s|<t-a}R`$ propagates initial velocity at $a$. The characteristic boundary terms vanish away from the vertex since the tangential derivative of $R$ there is zero. Integration against a test datum gives zero initial value and its prescribed initial velocity by the shrinking interval. The negative derivative of this propagator with respect to $a$ propagates initial displacement. To check the sign, differentiate the two initial identities at $t=a$, using the equation to set the second time derivative there to zero for zero initial displacement.

At the receiver put $t=1+r$. The displacement boundary contributes $p(r)/2$ and the velocity integral is $`\tfrac12\int_0^r R(t,1;s)p'(s)\,ds`$. Integrating it by parts supplies the other $p(r)/2$. The result is

```math
 \begin{aligned}
 Y(r)&=p(r)+(Kp)(r),\qquad (Kp)(r)=\int_0^r k(r,s)p(s)\,ds,\\
 k(r,s)&=-\tfrac12(\partial_a+\partial_s)R(1+r,a;s)\big|_{a=1}\\
 &=\frac{(1-s)^2-(1+r)^2}{8(1+r)}\,
 F'\!\left(\frac{s^2-r^2}{4(1+r)}\right).
 \end{aligned}
```

For example $k(r,r)=-r/(8(1+r))$. Dropping the derivative of the displacement propagator would change this answer.

## 2 · Infinitely many histories survive each time cut

Fix $`0<c<D<T`$. For each future $r\in(c,D)$ continue the kernel as a function of its **past variable** $s$ along the real interval $(-2-r,2+r)$. This real extension is only a device for testing linear independence. No measurements are made there.

The left endpoint gives an exact diagnostic,

```math
 \lim_{s\downarrow -2-r}(s+2+r)\,k(r,s)=\frac1\pi .
```

Indeed let $\eta=1-w$. Differentiate the integral and substitute $u=1-\eta x$. Then

```math
 \eta F'(w)=\frac1{2\pi}\int_0^{1/\eta}
       \frac{\sqrt{1-\eta x}}{\sqrt{x}(1+w x)^{3/2}}\,dx
 \longrightarrow \frac1\pi .
```

For $w\ge1/2$ the integrand extended by zero has an integrable majorant, and the limiting integral before the prefactor equals two. With $t=1+r$ one has $1-w=((t+1)^2-s^2)/(4t)$. Its derivative at $s=-t-1$ and the prefactor multiplying $F'$ there both equal $(t+1)/(2t)$. The negative endpoint matters because the prefactor vanishes at the positive endpoint.

Take any finite list of distinct future times. A linear combination of the corresponding rows vanishing on $(0,c)$ vanishes by real analyticity on the common continuation interval. At the left endpoint for the smallest $r$, every other row stays bounded. Multiply by its vanishing distance factor to force that coefficient to zero. Repeat. Thus even arbitrarily many rows are independent on the past interval.

Work on $L^2(0,D)$ split at $c$. The past-to-future block $B$ of $K$ has infinite rank. Otherwise its continuous row map into $L^2(0,c)$ would lie almost everywhere in one fixed finite-dimensional space, hence everywhere by continuity, contradicting row independence. The forward and inverse maps have block form

```math
 I+K=\begin{pmatrix} A&0\\ B&C\end{pmatrix},\qquad
 (I+K)^{-1}=\begin{pmatrix} A^{-1}&0\\ -C^{-1}BA^{-1}&C^{-1}\end{pmatrix}.
```

The diagonal blocks are boundedly invertible. For example, a bounded Volterra kernel with supremum $M$ on an interval of length $L$ has $`n`$th iterate bounded in operator norm by $(ML)^n/n!$, by ordered integration and the row and column integral bounds. This also proves causal uniqueness on continuous inputs. Inversion preserves the infinite cross-cut rank.

The conclusion holds for smooth raw histories supported strictly before the cut. Indeed $C_c^\infty(0,c)$ is dense in the past $L^2$ space. A bounded operator with finite-dimensional image on that dense subset would have finite-dimensional image everywhere. Extend each such raw history by zero to $[0,T]$, solve the inverse equation, and obtain smooth $p$ by differentiating the integral successively. It vanishes near zero by causality. Multiply by a smooth cutoff equal to one through $D$ and vanishing near $T$. This restores compact support of the launch while leaving the measured trace through $D$ unchanged. In particular all its time derivatives vanish on $[c,D]$. The trace after $D$ is unrestricted.

## 3 · A nonlinear receiver still has to remember

Allow a deterministic causal decoder with a state in $\mathbb R^d$ at the cut. Require only that the state depend continuously on the coefficients in every finite-dimensional smooth family of histories used here. After the cut, the state, the supplied time and the incoming value trace, including its time derivatives if desired, must determine the future outputs. Previous outputs available for rereading would constitute additional memory. No linearity or continuity of the output rule is needed.

Choose $d+1$ smooth histories as above whose recovered profiles $p_j$ are independent on $(c,D)$. With $x$ on the unit sphere $S^d$, launch $\rho\sum_j x_jp_j$ for any common scale $\rho>0$. This family obeys any prescribed positive upper bound on amplitude or a fixed finite list of positive derivative budgets by reducing $\rho$. Its measured traces are all zero from $c$ through $D$.

The cut state defines a continuous map from $S^d$ to $\mathbb R^d$. By [Borsuk–Ulam, stated on page 2 here](https://arxiv.org/pdf/1503.07597#page=2) some antipodal pair has the same state. The case $d=0$ is immediate. The decoder gives identical future answers, while the required profiles on that interval are opposite and nonzero. In fact the worst uniform error on this family is at least

```math
 \rho\min_{\|x\|_2=1}\left\|\sum_j x_jp_j\right\|_{C[c,D]}>0
```

by compactness and independence. This lower bound depends on the dimension and the chosen family. It gives no dimension-independent error floor.

This is an obstruction to **streaming every value of every admissible profile**. It need not apply to one preselected bit, a finite codebook or discontinuous encodings into ideal reals. Requiring the original profile itself to vanish after the cut would remove the decoding task used here. For the single directional launch, the proof treats only the time trace of the field and its time derivatives. A spatial gradient can carry further data.

### Exactly how much memory for finitely many deadlines?

There is a sharp finite counterpart. For every $n\ge1$ **there exists a list of $n$ future sampling times for which exactly $n$ real state coordinates are necessary and sufficient** for exact values on all admissible launches, under the continuity condition above. The times can be given to the receiver before launch.

For the lower bound take $n$ independent future profiles from section 2. Their evaluation vectors $\bigl(p_1(r),\ldots,p_n(r)\bigr)$ span $\mathbb R^n$ as $r$ varies in $(c,D)$, since an annihilating vector would contradict independence. Select $n$ such times giving an invertible evaluation matrix. The same antipodal argument on $S^{n-1}$ rules out $n-1$ coordinates even for these samples. It also rules out recovering every nonzero sign at those times without a prescribed minimum magnitude. At least one of the targeted samples differs in sign on the indistinguishable pair.

For sufficiency write $(I+K)^{-1}=I+L$. Its continuous resolvent kernel $\ell(r,s)$ is the alternating sum of the iterated kernels of $K$, since the $`j`$th term has absolute bound $M^j(r-s)^{j-1}/(j-1)!$ for $j\ge1$. For a deadline $r_i$ store just

```math
 Z_i(r)=\int_0^r \ell(r_i,s)Y(s)\,ds \qquad (0\le r\le r_i).
```

At that deadline output $Y(r_i)+Z_i(r_i)$. This works for **any** list using precomputed coefficients and exact arithmetic. It includes one preselected value or its sign with one accumulator. It also works for the even launch below by halving the trace.

There is a different counting result for a receiver with a finite set of internal states and no extra channel. Use the invertible evaluation matrix to realize all $2^n$ choices of sampled signs at one common positive magnitude. Scale them down together to meet any finite set of positive amplitude and derivative budgets. Since the raw future trace is identical, all these histories need distinct states at the cut. This gives at least $n$ bits there without a continuity assumption. The permitted magnitude may decrease with $n$. This bit count uses the value trace only. The metric need not agree for arbitrary non-antipodal launches.

### Can the receiver use gravity as another recording channel?

Two related launch families sharpen the distinction. Write $v_p$ for the scalar solution used above. On the $2\pi$ circle take the supports and time interval as before. The launch families below solve the scalar and Einstein equations of Limits, section 1. In both cases the integral of the axial flux vanishes by reflection. Fix the common additive constant of $\sigma$ by $\sigma(1,0)=0$.

* **Two directional fields.** Use $v_p(t,z)$ and $v_p(t,-z)$ on separate components of a flat target, dividing both by $\sqrt t$ to get the physical scalars. At the receiver both scaled values equal $Y$. This is a subfamily with equal rightward and leftward profiles. Any decoder that recovers both arbitrary profiles must work here. The reflected copy gives the opposite integrated momentum.
* **A single even field.** Use $v_{\rm e}(t,z)=v_p(t,z)+v_p(t,-z)$ on one component. The scaled trace is $2Y$ and the normal derivative is identically zero on the line by reflection. During the silent interval **every spacetime derivative of this scalar at the receiver vanishes**. Odd axial derivatives vanish by parity. For the even ones, iterate $\partial_z^2 v_{\rm e}=(\partial_t^2+1/(4t^2))v_{\rm e}$ and use the identically zero trace. Transverse derivatives vanish throughout. This variant asks for the common incoming profile from two equal counterpropagating launches. It does not establish the same statement for the spatial gradient of a single directional field.

In either family reversing $p$ reverses every signal field. The right sides of both Einstein equations for $\sigma_t,\sigma_z$ are quadratic in the scalar derivatives apart from the common background term. Thus **the antipodal histories have exactly the same metric everywhere**, including the same proper time along the line. Reflection also gives $\sigma_z(t,0)=0$. The receiver can stay there on a timelike geodesic.

One may now let the cut state depend continuously on the enlarged observation family, including metric data. Its dependence on the launch coefficients still gives a continuous map from $S^d$ to $\mathbb R^d$. The antipodal pair selected for that map sees identical future metric data and identical future point observations as specified for each family. Hence the same lower bound holds, even with gravity as a side channel. In the even family it holds with the entire local scalar derivative data as well. A reader that perturbs the field, moves to another worldline or accepts messages from other positions has a different data set.

## 4 · A constructive bound for finite accuracy

The very small physical interval of the kernel argument makes approximation inexpensive. Put

```math
 Q=\frac{T^2}{4(1+T)}<\frac18,\qquad -Q\le w\le0.
```

On this interval $`0<F'(w)\le F'(0)=1/4`$ by the integral. The absolute prefactor in $k$ is at most $1/4$, so $`\|K\|_{\infty\to\infty}\le1/16`$ and exact inversion amplifies additive trace error by at most $16/15$. For $m\ge1$ interpolate $F'$ at the $m$ Chebyshev zeros shifted to $[-Q,0]$, obtaining a polynomial $H_{m-1}$ of degree at most $m-1$.

For completeness the normalized derivative $F^{(m+1)}(w)/m!$ is bounded by $d_m=(m+1)c_{m+1}$ because all derivatives in the integral are increasing for real $w\le0$. Here $d_0=1/4$ and $d_{j+1}/d_j=1+1/[4(j+1)(j+2)]$, so $d_m\le e^{1/4}/4<1/3$. The monic nodal polynomial has supremum $2(Q/4)^m$ by scaling $\cos(m\arccos x)$ from $[-1,1]$. The interpolation remainder, obtained by applying Rolle's theorem $m$ times after subtracting a multiple of that nodal polynomial, therefore gives

```math
 \|F'-H_{m-1}\|_\infty\le\tfrac23(Q/4)^m,\qquad
 \|K-K_m\|_{\infty\to\infty}\le\tfrac16(Q/4)^m ,
```

where $K_m$ substitutes the interpolant into the kernel. Since $`\|K_m\|\le1/16+1/192<1/6`$, its inverse correction satisfies $`\|(I+K_m)^{-1}\|\le6/5`$.

**Only $2m$ running real numbers are needed.** As a polynomial in the earlier time $s$, the approximate kernel has degree at most $2m$. Its two highest coefficients are in the ratio fixed by $s^2-2s$ because the interpolant uses only even powers of $s$. Thus expand $k_m(r,s)=\sum_j a_j(r)b_j(s)$ in the $2m$ functions

```math
 1,s,\ldots,s^{2m-2},\quad s^{2m}-2s^{2m-1}.
```

Run the causal system with $M_j(0)=0$,

```math
 \widehat p(r)=Y_{\rm measured}(r)-\sum_j a_j(r)M_j(r),\qquad
 M_j'(r)=b_j(r)\widehat p(r).
```

Its integral equation is exactly $(I+K_m)\widehat p=Y_{\rm measured}$. For trace noise of supremum at most $\nu$, subtraction of the true equation gives

```math
 \boxed{\|\widehat p-p\|_\infty
 \le \tfrac65\nu+\tfrac15(Q/4)^m\|p\|_\infty
 \le \tfrac65\nu+\tfrac15\,32^{-m}\|p\|_\infty .}
```

Any sign at a sample whose magnitude exceeds this error is recovered correctly. The state count concerns an ideal continuous-time observer with known coefficients and time. It does not include sample spacing, finite arithmetic, storing program constants, or the energy of the detector. In particular a small number of real variables need not mean a small number of bits. No optimal convergence rate is claimed.

## 5 · Independent checks

Run **python -B memory.py** with NumPy. The [transcript](memory.txt) compares a direct second-order wave solver with the integrated kernel on the test ramp $p(s)=s^6$ for positive $s$ through $0.9$, zero to the left. The ramp is a finite-regularity numerical test. The infinite-rank proof uses smooth compactly supported launches. The script also checks sampled minors at two decimal precisions, the inverse block identity, three precomputed deadline accumulators and a silent future segment of a discretized trace. The minors become tiny quickly, so numerical rank alone would be a poor test of exact recoverability.

The last rows implement the running moments by fourth-order Runge–Kutta at two step sizes. The displayed analytic bound refers to the continuous equations. Quadrature, interpolation arithmetic and time discretization contribute further numerical errors. Results below $10^{-12}$ are grouped at that threshold. The computational evidence checks the formulas. The exact obstruction uses the endpoint singularity and the topology of the cut state.
