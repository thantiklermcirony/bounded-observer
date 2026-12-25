# Can one observer receive the record?

**Daniel John Murray · Bounded Observer · R187 · Expansion, causal access and the cost of waiting**

[Guide](README.md) · [Exact arithmetic](horizon.py) · [Transcript](horizon.txt)

The R186 density clock leaves a collective record. Its five windows finish at a fixed density even when the physical volume is increased. How much of that record can reach a receiver after the copy?

Here is a finite separation within an explicit model. The chance that at least one pointer changed is **above 0.55277** under the reduced rule and **below 0.000000023** under the common rate. Yet at any one future event, the probability of any outcome inferred locally from the completed internal records differs between those rules by **less than 0.0000105**. This includes joint quantum measurements of all the data and pointers within reach.

The example uses a uniform bosonic mode on an expanding flat three-torus. An arbitrarily small positive vacuum density can matter at late times even when it has almost no effect during preparation. A family of examples below separates the limits of large volume and long observation time. With pure radiation every finite torus can eventually send its records to a point. A protocol for counting sparse signals then has finite receiving rate and a bounded energy budget in probability, given specified transport resources.

These results address information from the **completed record**. We assume the same post-copy spacetime and causal measurement rules for both prescriptions, with no independent side channel containing the answer. Earlier interventions, an already correlated receiver, and an assumed direct measurement of a global occupation are different experiments. The spatial readout and the continuation of the metric are explicit extra inputs to the homogeneous theory.

## 1. The scale and its sources

Use units with metric light speed one. Let $`x=(n_*/n)^{1/3}`$ be the R186 density reading, so the physical number density at fixed $x$ is independent of $N$. Take

```math
 ds^2=-d\tau^2+x^2 d\mathbf r^2,\qquad
 \mathbf r\in(\mathbb R/L\mathbb Z)^3,\qquad L=(N/n_*)^{1/3}.
```

Here $\tau$ is the proper time of a comoving observer. The cube with periodic boundaries allows a uniform mode with no edge. This is a choice of topology. Write $\kappa=8\pi G/3$ and

```math
 H_*=\sqrt{\kappa n_* E},\qquad
 \lambda=\frac{2}{\hbar}\sqrt{\frac{E}{\kappa n_*}}=768768 .
```

The matter baseline is $NE/x$. Allow an additional homogeneous dust inventory of total rest energy $\gamma E$ and a vacuum density $`\rho_\Lambda=\delta^2 n_* E`$, with $\gamma,\delta\ge0$. The extra energy in units of the baseline is
$$
 r(x)=\gamma x/N+\delta^2 x^4 .                                           \tag{1}
$$
The dust term is an averaged mass budget. A localized apparatus would also have an inhomogeneous field.

For clarity, in each active window $j\le x\le j+1$ define $b=[4(x-j)(1-x+j)]^3$, $`B_1=\int b\,dx=16/35`$ and $`B_2=\int b^2\,dx=1024/3003`$ over one window. With $Y,Z$ the Pauli operators, $D=|1\rangle\langle1|\otimes Y_{\rm pointer}$, $S_O=\sum_i O_i$, choose in order
$$
 (s,O)=(\beta,Y),(\eta,Z),(-\eta,Z),(-\beta,Y),(2\beta,D),\qquad
 \beta=\frac{\pi}{2\lambda B_1},\quad\eta=1/256 .
$$
Each constituent has a data bit and an initially blank pointer. All start in zero. The symmetric internal sector represents one occupied spatial mode. The reduced and common-rate generators per unit $x$ in phase units, up to scalars, are respectively
$$
 N\lambda\sqrt{I+r+s b S_O/N},
 \qquad
 \frac{\lambda s b S_O}{2\sqrt{1+r+s b\langle S_O\rangle/N}} .             \tag{2}
$$
These follow by adding (1) to the same source before solving the R186 homogeneous constraint or computing the common tangent. Denote $`r_*=\sup_{1\le x\le6} r(x)=6\gamma/N+6^4\delta^2`$. Sections 5 and 6 prove the uniform bounds

```math
 \mathbb E_0[J]<4.05,\qquad
 T_{\rm red}\le700\sqrt N\,r_*,\qquad
 T_{\rm common}\le1700\sqrt N\,r_* .                                     \tag{3}
```

Here $N\ge2$, $J$ counts data ones in the unperturbed reduced state, and $T$ denotes trace distance of each final state from its own zero-extra-source state. The copy preserves $J$. Unperturbed common-rate evolution leaves all data and pointers blank.

After $x=6$ all internal energies coincide and the expansion rate under the stated continuation is

```math
 H^2=(\dot x/x)^2=H_*^2 x^{-4}(1+\gamma x/N+\delta^2 x^4).                 \tag{4}
```

This step assumes classical expanding metric propagation after the record. The radiation pressure is $`n_* E/(3x^4)`$, dust pressure zero and vacuum pressure $-\rho_\Lambda$. Each source separately obeys $\dot\rho+3H(\rho+p)=0$. During the active windows the extra sources add to the R186 stress, leaving its internal density derivatives at fixed external sources unchanged. Vacuum energy can cause acceleration without a negative total energy density. No extra source is silently dropped from the timing equation.

## 2. The past cone is a sampling rule

For a comoving receiver at reading $X\ge6$ the allowed comoving path length from the copy surface is

```math
 D(X)=\int_{\tau_6}^{\tau_X}\frac{d\tau}{x}
 = H_*^{-1}\int_6^X \frac{dx}{\sqrt{1+\gamma x/N+\delta^2 x^4}} .          \tag{5}
```

Every causal path satisfies the first length bound, and radial null paths along shortest representatives attain it. Relays cannot increase it. For an isotropic speed limit $v(x)\le1$ relative to the fluid, insert $v(x)$ in the integrand. Equivalently for a chosen metric lapse use the null speed given by that metric. This is a conformal distance, which is generally different from the instantaneous Hubble radius. For context see [Davis and Lineweaver on cosmological horizons](https://arxiv.org/abs/astro-ph/0310808).

Put $z=D(X)/L$. The fraction of the copy surface in the cone is

```math
 f=F(z)=\mathrm{vol}\{u\in[-1/2,1/2]^3:\|u\|\le z\}.
```

It is the same for every receiver position. For $z\le1/2$ this is $4\pi z^3/3$. For $1/2\le z\le1/\sqrt2$ the six spherical caps are disjoint and
$$
 F(z)=4\pi z^3/3-2\pi(z-1/2)^2(2z+1/2) .
$$
At $z\ge\sqrt3/2$ all points are in reach. The unique radius for $`F(z_*)=2/3`$ lies at $`0.54815681479749<z_*<0.54815681479750`$.

**Why the volume fraction gives thinning.** Extend the uniform occupied orbital to a spatial mode description on the copy slice. For each internal level $s$, decompose the creation operator into the normalized restrictions of that orbital to the cone and its complement,

```math
 a_s^\dagger=\sqrt f\,a_{s,\mathrm{in}}^\dagger+
                  \sqrt{1-f}\,a_{s,\mathrm{out}}^\dagger .              \tag{6}
```

Other spatial modes are initially empty. This is just the orthogonal decomposition of a constant wave function. The same algebra occurs in [bosonic loss channels](https://arxiv.org/abs/1706.06746). The spatial split is a readout assumption about the mode. R186 by itself gives no local field detector.

Expanding (6) on number states gives independent binomial splits for the four occupations conditional on their values. Number measurements on the two regions are diagonal in these occupations, so coherences between different total occupation vectors cannot affect the probabilities. In particular if $K$ denotes the global pointer count, then
$$
 K_{\rm in}\mid K\ \sim\ \mathrm{Binomial}(K,f).                    \tag{7}
$$
No particle labels have been assigned spatial positions. Likewise the total number $M$ in the cone has distribution $\mathrm{Binomial}(N,f)$ for any internal state. The reduced local state is block diagonal in $M$, since different complementary numbers are orthogonal.

**Joint quantum bound.** For the unperturbed reduced state, a constituent with a nonblank pointer must also have data one. The operator $D$ never flips data and never acts on the pointer of a zero. In each $M$ block the local all-blank vector is pure. The probability of its orthogonal complement, averaged over $M$, is at most $f\mathbb E_0[J]$ by (6). The common rule has the same block weights and the pure blank vector in each. The trace distance to a pure reference is at most the square root of the failure probability of its projector, by purification and contraction. Concavity of the square root and (3) therefore give, for any event $B$ available through those local systems,

```math
 \left|\Pr_{\rm red}(B)-\Pr_{\rm common}(B)\right|
 \le \min\{1,\ \sqrt{4.05f}+2400\sqrt N\,r_*\}.                             \tag{8}
```

This uses a common causal processing map after the copy. We allow access even to **all** the local modes in the cone, so a realistic detector can do worse. For ordinary pointer counts the unperturbed difference in nonempty probability is at most $4.05f$ by Markov's inequality. The stronger permission in (8) includes coherent tests involving the data.

## 3. The deadline and the transition at small vacuum density

Suppose $`\sqrt N r_*\to0`$. The R186 Limit theorem then survives by (3). In particular its global count has probability generating function in the limit
$$
 G(t)=[1+\nu(1-t^2)]^{-1/2},\qquad
 \nu=(2-4\chi+32\chi^2)^2,\qquad \chi=\lambda\beta^2 B_2/8 .
$$
When the accessible fraction converges to $f$, equation (7) gives $G(1-f+ft)$ for the retained count. The parity score of positive even counts minus odd counts tends to $G(1-2f)-G(1-f)$. A possible all-changed endpoint is negligible for a growing sample by tightness. This score is positive precisely for $f>2/3$, since $(1-2f)^2>(1-f)^2$ is equivalent to $f(3f-2)>0$. Other tests have different thresholds. In particular a nonempty count retains some discrimination at every $f>0$.

**Radiation alone.** For $\gamma=\delta=0$, the reading for coverage $2/3$ and the elapsed proper time are

```math
 X_*=6+H_* z_* L,\qquad
 \tau_*-\tau_6=(X_*^2-36)/(2H_*) .
```

A limiting positive parity margin requires a limiting fraction strictly above $2/3$. Any deadline with elapsed time $o(N^{2/3})$ gives vanishing fraction and, by (8), vanishing local discrimination. The order $N^{2/3}$ in proper time is attainable for fixed coverage by the idealized communication scheme in §4. A fixed finite dust budget changes the integral in (5) by a relative $o(1)$ at $X=O(L)$.

**Vacuum and radiation.** For $\delta>0$ the conformal future is finite. For any nonnegative dust content,

```math
 D(\infty)\le \frac{C}{H_*\sqrt\delta},\qquad
 C=\int_0^\infty\frac{du}{\sqrt{1+u^4}}
   \in(1.85407467730137,1.85407467730138).
```

Substitute $`u=\sqrt\delta\,x`$ in (5). For $\delta\to0$ with $\gamma/(N\sqrt\delta)\to0$, the integral after this substitution tends to $C$ by domination by $(1+u^4)^{-1/2}$. Here the small parameter $`\delta=H_\Lambda/H_*`$ is a **rate ratio**. The vacuum density fraction at $x=1$ relative to the radiation baseline is $\delta^2$.

Take a family with $\gamma$ fixed, $\delta=c N^{-p}$, $c>0$. The matter parameters and the density at each fixed reading are held fixed. The cosmological term is varied across models. For $p>1/4$ the perturbation in (3) vanishes. The resulting coverage depends on $p$ as follows.

| Vacuum rate scaling | Maximum accessible fraction as $N$ grows |
|---|---|
| $`1/4<p<2/3`$ | Zero, even with unlimited waiting |
| $p=2/3$ | $`F(C n_*^{1/3}/(H_*\sqrt c))`$ |
| $p>2/3$ | One, with finite reception times for sufficiently large $N$ |

For the last row substitute $x=L u$ in (5) and go to $X$ of order $L$ with a sufficiently large constant. Both added terms tend to zero uniformly over that interval. At the critical scaling the supremum of the limiting parity score is positive precisely for

```math
 c<\left(\frac{C n_*^{1/3}}{H_* z_*}\right)^2 .
```

The coefficient is $11.44049483545$ to the displayed precision when $`n_*^{1/3}/H_*=1`$. Equality places the threshold at the limiting horizon, with no positive limiting margin. The exponent $1/4$ above is a sufficient condition from a state error bound. Necessity at that end is open.

The small-vacuum construction makes the preparation close to the original in both prescriptions while denying access to the resulting record. For a fixed positive $\delta$ the geometric fraction still vanishes, but this proof no longer controls the original clock statistics as $N$ grows.

## 4. Can a receiver handle the messages?

Here is one conditional protocol for the score. Specify local, number-resolving detection at the copy slice, with one inward signal per changed pointer along a shortest null path. Suppose the receiver has a known deadline, can process one arrival per fixed conformal interval $w>0$, and can distinguish the signal from background. These are physical assumptions. The protocol does not require one message per blank pointer.

Conditional on $K$ the positions of the changed pointers in a spatial number measurement have the law of $K$ independent uniform draws. This follows by the multinomial version of (6) on any finite partition, followed by refinement. Distances to the receiver have probability density bounded by $3\pi/L$, since a shell of radius $r\le\sqrt3 L/2$ occupies at most $`4\pi r^2\,dr`$ of volume. For $K\le m$, a union bound gives
$$
 \Pr(\text{two arrivals within }w\mid K)\le
             \binom m2\frac{6\pi w}{L}.
$$
Allowing one additional interval to complete each reception loses at most $3\pi m w/L$ in a shell at the deadline. The remaining probability of more than $m$ signals is bounded by $`4.05/m+700\sqrt N r_*`$ under the reduced rule. Thus taking $m$ large and then $N$ large makes the total failure probability arbitrarily small in the controlled regime. A fixed conformal processing interval corresponds to proper duration of order $x w$ when the scale changes little during reception. A fixed minimum proper processing time is also accommodated because $x\ge6$.

The receiver needs only a seen flag and a parity bit for the positive-even minus odd score. The exceptional all-changed endpoint is negligible in the growing-sample limit. Exact counting of every possible total without that approximation requires at least $\lceil\log_2(N+1)\rceil$ output bits. The protocol's reliance on silence requires reliable coverage, a clock and low dark counts. The finite 64-pointer error guarantee of R186 would require a separate analysis of these communication errors.

**Stress budget.** As a possible accounting after completion, reserve a fraction $`0<q\le1`$ of a changed constituent's radiation-like energy for a signal of emission energy $qE/6$. If that energy is converted into a freely propagating massless packet, its later local energy is $qE/x$. Indeed spatial translation symmetry conserves the covariant comoving momentum and a comoving tetrad divides its magnitude by $x$. On a trial with $K\le m$, at most $mqE/x$ of the radiation inventory is in signals, a fraction $mq/N$. This is redistribution if debited at emission. Free streaming preserves the volume-averaged radiation energy law up to absorption. The spatial trace of a massless packet's stress equals its energy density. An inward beam nevertheless has a directional stress.

For example, if packets are instead accumulated as rest energy after absorption, the total added rest mass is at most $mqE/6$ on the same trials. Its ratio to the baseline is at most $mqx/(6N)$, vanishing at $x=O(L)$ for fixed $m$. A fixed initial averaged rest budget is already priced by $\gamma$ in (1). This shows compatibility of the timing, finite message rate and averaged energy bounds on trials of arbitrarily high probability. It does not establish a spatially resolved solution with a laboratory. Conversion of internal excitations to directed packets, recoil, the cost of distributed detectors, finite apertures, diffraction, local stress, noise, erasure and the ability to detect redshifted energy are outside this protocol. A permanent energy overhead per constituent during the clock operation must enter (2) and can spoil the perturbative estimate. The causal upper bound (8) needs none of these communication efficiencies.

## 5. Why the source error grows only as the square root of the number

We prove (3) without assuming convergence of unbounded count moments. First set $r=0$. Write $X_N,Y_N,Z_N$ for sums of the Pauli matrices and $J=(N-Z_N)/2$. After removing the linear preparation and its inverse, the actual first four windows act as

```math
 R_-(Y_N)\,\exp(iF_N(X_N))\,R_+(Y_N)
```

on the all-zero data vector. The unperturbed linear rotations have exponential angles $\pm\pi/4$, conjugating $Z_N$ to $\pm X_N$. The paired middle function is even. The functions $R_\pm$ are unitary phases left after subtracting the constant and linear terms of the respective preparation windows. For an eigenvalue $m$,

```math
 F_N(m)=N\lambda\int_0^1
 \left(2-\sqrt{1+\eta b m/N}-\sqrt{1-\eta b m/N}\right)\,dt ,
 \qquad b=[4t(1-t)]^3 .
```

By differentiating twice, each residual phase $\phi(m)$ satisfies
$$
 |\phi'(m)|\le c |m|/N,\qquad
 c_\beta=2\chi(1-\beta)^{-3/2},\qquad c_Z=2(1-\eta)^{-3/2},               \tag{9}
$$
with $c_\beta$ for each preparation and $c_Z$ for the middle pair. Indeed the first derivatives vanish at zero and the second derivatives are bounded by $c/N$ using $\lambda\eta^2 B_2/4=1$.

**A finite spin estimate.** Let $A=\sum_i A_i$ with every $A_i$ the same Pauli axis and $U=e^{i\phi(A)}$. For a second axis $B_i$ anticommuting with $A_i$, put $P_i=(1-B_i)/2$. Since $B_i A B_i=A-2A_i$ and all terms in $A$ commute,

```math
 \sum_i\|[P_i,U]\psi\|^2
 \le \frac{c^2}{N^2}\sum_i\int_0^1
                    \langle(A-2t A_i)^2\rangle_\psi\,dt
 =c^2\left[(1-2/N)\frac{\langle A^2\rangle_\psi}{N}+\frac4{3N}\right].     \tag{10}
```

To get the inequality, bound the exponential difference by the integrated phase derivative between the two eigenvalues, then use Cauchy–Schwarz in $t$. The segment stays inside $[-N,N]$ on the joint spectrum. With $B_i=Z_i$ the square root of the right side bounds the increase of $\sqrt{\langle J\rangle}$ by the triangle inequality on the list of projected vectors. For any such $B_i$ it also bounds $`\|[\sum_i B_i,U]\psi\|/(2\sqrt N)`$.

Apply (10) first to $R_+$ on the blank input, where $\langle Y_N^2\rangle=N$. The resulting state has $\sqrt{\langle J\rangle}\le c_\beta$ and $`\|X_N\psi\|/\sqrt N\le1+2c_\beta`$, by using the two choices $B_i=Z_i,X_i$. After the middle pair,
$$
 \sqrt{\langle J\rangle}\le b_m=c_\beta+c_Z(1+2c_\beta).
$$
For these bounds the bracket in (10) is at most $a^2$ whenever $`\|A\psi\|/\sqrt N\le a`$ with $a\ge1$ and $N\ge2$. The symmetric spin identity $X_N^2+Y_N^2+Z_N^2=N(N+2)I$ follows from the two-spin swap identity on the symmetric space. Hence just before $R_-$,

```math
 \|Y_N\psi\|/\sqrt N\le b_y=\sqrt{2+4b_m^2},\qquad
 \sqrt{\langle J\rangle_{\rm final}}\le b_e=b_m+c_\beta b_y .
```

The copy commutes with $J$. The [rational check](horizon.py) gives $b_e^2<4.05$.

**Perturb the source.** In a reduced window subtract the scalar at $S_O=0$. Differentiating the square root once in $r$ and once in $s b S_O/N$ bounds the integrated phase change on a vector $\psi$ in norm by

```math
 K_0 |s| r_*\,\|S_O\psi\|,\qquad
 K_0=\frac{\lambda B_1}{4(1-\eta)^{3/2}}.
```

The same bounds hold for the difference of the window unitaries, in the window eigenbasis. In a telescoping difference evaluate each on the unperturbed incoming state. The five bounds on $`\|S_O\psi\|/\sqrt N`$ are respectively
$$
 1,\quad 1+2c_\beta,\quad 1+2c_\beta,\quad b_y,\quad b_e .
$$
The middle windows preserve $Z_N$ statistics, and the extracted $Y$ rotations preserve $Y_N$. Before the copy, distinct single pointer flips are orthogonal on blank pointers, so $`\|S_D\psi\|^2=\langle J\rangle`$. Multiplying by $K_0|s|$ and summing gives a coefficient below 700.

The common-rate trajectory is an identical product. Let $d$ be the one-constituent vector distance, up to a phase, from the unperturbed trajectory at a window entrance. The difference in the two one-constituent means of $O$ is at most $2d$, and each mean stays constant in that window. The derivative of the scalar rate in (2) therefore gives

```math
 d_{\rm next}\le(1+2K_0 s^2)d+K_0|s|r_*.
```

Starting at zero, the five steps give $`d_{\rm final}<1700r_*`$ for $`r_*>0`$. For two pure products with one-factor overlap magnitude $u$, their trace distance is $\sqrt{1-u^{2N}}\le\sqrt{N(1-u^2)}\le\sqrt N d_{\rm final}$. This completes (3).

## 6. A finite separation without an asymptotic substitution

Choose model units and parameters

```math
 \hbar=n_*=H_*=1,\qquad \kappa=2/\lambda,\qquad E=\lambda/2,\qquad
 \gamma=1,\quad N=10^{36},\quad\delta=10^{-16}.
```

Then $L=10^{12}$, $`r_*=6/N+1296\cdot10^{-32}`$ and $D(\infty)<1.8541\cdot10^8$. The maximum fraction is below $2.68\cdot10^{-11}$. By (8) every available event probability differs by less than $1.05\cdot10^{-5}$. The common rule gives global nonempty probability below $2.3\cdot10^{-8}$ by (3).

We still need a **finite** lower bound for the global count under reduction. Set $r=0$ initially and call the all-zero data vector $v$. An expansion of the middle phase through the cubic term with fourth derivative remainder gives, for $|m|\le N$,
$$
 |F_N(m)-m^2/N|\le
 \frac5{16}\frac{\eta^2}{(1-\eta)^{7/2}}\frac{m^4}{N^3}.
$$
This follows from $|(\sqrt{1+u})^{(4)}|\le15/[16(1-\eta)^{7/2}]$, $\int b^4\le B_2$ and the calibration in (9). For the **blank amplitude**, remove the two end residuals by testing each against $v$ on its own side. By (9) their combined cost is at most $\sqrt3 c_\beta$, because $\langle Y_N^4\rangle_v=3N^2-2N$. The middle replacement by $\exp(iX_N^2/N)$ costs less than $1/N$ using the same fourth moment for $X_N$. Thus the reference blank amplitude to estimate is
$$
 \mathbb E\exp(i Z^2),\qquad Z=N^{-1/2}\sum_{i=1}^N \sigma_i
$$
for independent fair signs.

Replace the signs by independent standard normals one at a time. For $g(z)=e^{iz^2}$, $|g^{(4)}(z)|\le12+48z^2+16z^4$. At each replacement let $W$ be the other terms in the normalized sum and $h$ the incoming sign or normal divided by $\sqrt N$. The first three moments match. Since $W$ is symmetric with second moment at most one and fourth at most three, the fourth-order Taylor remainder after averaging is bounded by
$$
 \frac{108\mathbb E h^4+144\mathbb E h^6+16\mathbb E h^8}{24} .
$$
Indeed expand the bound on $g^{(4)}(W+t h)$ under the integral remainder and use $0\le t\le1$. Adding the two remainders uses moment sums $4/N^2,16/N^3,106/N^4$. The total over $N$ replacements is below $185/N$. For a standard normal the amplitude is $(1-2i)^{-1/2}$ by Gaussian integration. Consequently
$$
 \big|\Pr_0(J=0)-1/\sqrt5\big|\le
 2\big(\sqrt3 c_\beta+186/N\big).
$$

Finally, conditional on $J=j$, the linear copy puts a one in every active pointer. The nonlinear phase remaining after the linear term is at most $4\chi(1-2\beta)^{-3/2}S_D^2/N$ in absolute spectral value. For blank pointers $\langle S_D^4\rangle=3j^2-2j$ on this sector by the independent fair signs in its $Y$ measurement. Thus for $j>0$ the probability of missing all changes is bounded by the squared vector error. Averaging, and using $j^2\le Nj$, bounds the total missed probability by
$$
 3[4\chi(1-2\beta)^{-3/2}]^2 b_e^2/N .
$$
Subtract this, the blank probability bound and the reduced part of (3) from one. The result exceeds **0.55277**. All estimates hold at the specified finite $N$.

## Reproduction and scope

Run [horizon.py](horizon.py) with standard Python 3. It encloses $\pi$ by the alternating arctangent series in Machin's identity and square roots by integer bounds. For the conformal constant, inversion on $[1,\infty)$ gives $C=2\int_0^1(1+u^4)^{-1/2}du$. Expand with $y=(2u^4-1)/3$, so $|y|\le1/3$ and the integrand is $\sqrt{2/3}(1+y)^{-1/2}$. Integrate 45 terms as rational polynomials and bound the remaining series geometrically. Bisection of the six-cap formula gives the coverage radius. The [transcript](horizon.txt) uses outward rounding.

The theorem separates three requirements. The matter law must produce a record. That record must have a local representation accessible in the receiver's past cone. The receiver must have enough time, energy and measurement capability to turn the available part into a decision. This model supplies a conditional example and a causal obstruction. It leaves dynamical localization of the mode and construction of a receiver with its own resolved gravitational field open.
