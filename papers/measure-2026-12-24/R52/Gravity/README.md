# What three readings of the expansion can rule out

**R52 · Homogeneous dynamics for a finite fermionic lattice**  
[Calculation](check.py) · [Results](results.txt)

An excitation can move into a massive state and back. Its temporary stay leaves more energy at every later finite scale than pure radiation redshift would allow. **Three readings can detect the return.** In §4 they exclude both irreversible storage and any separately conserved barotropic replacement with decreasing density and nonnegative $dp/d\rho$. The same test works at the high-frequency parameters of the main transfer example. None of the readings distinguishes the two signs carried by the excitation.

These are deductions in an assumed homogeneous semiclassical model. They do not imply that an observed cosmic component is a lattice or that a reversal uniquely identifies a quantum process.

## 1. Launch and action

Use $c=\hbar=1$, $K_g=1/(16\pi G)$ and reference rate $H_0>0$. Coordinate time $t$ carries dimensionless lapse $n$ with $`d\sigma=n\,dt=H_0\,d\tau`$. Let $b=1$ initially, $h=\dot b/(nb)$ and $N v_i b^3$ be the physical volume of $N$ cells. A dot here means $d/dt$.

On a finite periodic lattice take fixed translation-invariant Hermitian matrices $M,R\ge0$ on the one-particle space without flavor. One-particle energies are in units of $H_0$. The Hamiltonian is $H_b=M+R/b$ tensored with the identity on two flavors. Write $\widehat H_b=d\Gamma(H_b\otimes I_2)$ for its number-conserving sum over particles. The canonical basis is comoving, with no other metric dependence. Initially occupy each orbital $L_j$ once with either sign, leaving storage modes $S$ and all other modes empty. Let $P_L$ project onto the span of all $L_j$ without the signs.

Use the reduced action

```math
\begin{aligned}
S=\int dt\ \bigg\{&
 -{\cal A}\left[\frac{b\dot b^2}{n}+n b^3(1+b^{-3})^2\right]\\
&+\frac i2\left(\langle\Psi|\dot\Psi\rangle-
\langle\dot\Psi|\Psi\rangle\right)
-n\langle\Psi|\widehat H_b|\Psi\rangle\bigg\},
\qquad {\cal A}=6K_g H_0 N v_i .
\end{aligned}
```

The first term is the flat scale-factor kinetic term after discarding a boundary term. The prescribed background density in units $6K_g H_0^2$ is $1+2b^{-3}+b^{-6}$, a sum of vacuum, dust and stiff components. The reduced model assumes isotropic sourcing. A single scale variation only measures the trace of a spatial stress. Translation symmetry alone cannot establish the full local momentum and shear equations.

Varying the normalized state gives $i\Psi_\sigma=\widehat H_b\Psi$ up to a scalar phase. Write $i U_\sigma=H_b U$, $U(0)=I$. For every flavor-independent one-body operator $A$ its expectation per site is
$$
 [A]=\frac1N\mathrm{Tr}(\gamma A),\qquad
 \gamma=U P_L U^\dagger .
$$
Indeed each occupied orbital evolves as $U L_j$ with its own unchanged flavor. Summing their one-body projectors and tracing out flavor gives this $\gamma$ for **every** sign string. It is translation invariant. Put
$$
 m=[M],\quad r=[R],\quad E=m+r/b,\quad E_i=E(1)>0,\qquad
 \lambda=\frac{N E_i}{\mathcal A}=\frac{E_i}{6K_g H_0 v_i}.
$$

Lapse variation and the matter volume variation at fixed state give
$$
 h^2=(1+b^{-3})^2+\frac{\lambda E}{E_i b^3},\qquad
 \rho=\frac{H_0 E}{v_i b^3},\qquad
 p=-\frac{H_0}{3v_i b^2}[\partial_b H_b]
   =\frac{H_0 r}{3v_i b^4}.
$$
Here $\rho,p$ are the lattice contributions alone. In particular $0\le p\le\rho/3$. The $b$ equation on the expanding branch is
$$
 h_\sigma=-3b^{-3}(1+b^{-3})
 -\frac{\lambda}{2E_i b^3}(3m+4r/b).
$$
It also follows by differentiating the constraint using the work law below. Taking the positive root and evolving $b,U$ fixes a unique smooth solution from launch. The bounds in §3 prevent finite-time blowup. Thus the common source for a prescribed $b$ gives a common **self-consistent** $b$ for all signs.

## 2. What survives noncommutation

Write primes for $d/db$ and $C=i[R,M]$. The Heisenberg equation gives
$$
 m_\sigma=[C]/b,\qquad r_\sigma=-[C],\qquad
 b m'=-r',\qquad E'=-r/b^2.
$$
The work identity is equivalent to $\rho_\sigma=-3h(\rho+p)$. No commutation assumption enters. The following dimensionless function uses only the expansion at a measured scale, given the background and launch load.
$$
 F(b)=\frac{b^4}{\lambda}\left[h^2-(1+b^{-3})^2\right]=\frac{bm+r}{E_i},
 \qquad F(1)=1 .
$$
It follows that
$$
 \boxed{\frac m{E_i}=F',\qquad
 \frac r{E_i}=F-bF',\qquad
 \frac{[C]}{E_i}=b^2h F''.}
$$
Thus curvature in this plot measures the **signed** exchange. Its magnitude is bounded by $`\|C\|/(E_i b^2 h)`$. The normalized rest energy tends to a limit as $b\to\infty$, since this bound is integrable. If $M$ equals a known positive constant times the storage projector, the slope determines the stored occupation. In general it determines a weighted mean energy only. The state, phases, matrices and sign string remain undetermined.

For a permanent store the transfer measure must be nonnegative. Indeed on an interval starting at 1, the representation

```math
 F(b)=1+\int_{[1,b]}(b/y-1)\,d\mu(y),\quad
 \mu\ge0,\qquad \mu([1,b])\le1
```

holds for a lattice history exactly when $F''\ge0$. Allow an initial atom $F'(1)$ if the initial rest energy is positive. The rest of the measure is $`d\mu=y F''(y)\,dy`$, giving total $1-r(b)/E_i$. Conversely each kernel is convex as a function of $b$ when set to zero below $y$. This is the inverse for the permanent-store model of R51. The finite lattice allows $F''<0$ while preserving positivity and the same work law.

## 3. A universal comparison and its exact threshold

As $F'\ge0$ and $E'\le0$, one has $1\le F\le b$ and
$$
 (1+b^{-3})^2+\lambda b^{-4}
 \ \le\ h^2\ \le\
 (1+b^{-3})^2+\lambda b^{-3}.
$$
The endpoints are pure radiation and pure dust of the same launch density. These comparisons hold at **equal scale**. Integrating $d\sigma=db/(bh)$ and inverting also bounds $b(\sigma)$ between the radiation and dust solutions. In particular
$$
 e^\sigma\le b\le e^{h_i\sigma},\qquad h_i=\sqrt{4+\lambda}.
$$
For two different loads $\lambda_2\ge B\lambda_1$ the second rate at equal scale dominates throughout $1\le b\le B$ by the same bounds. Multiplying the load while retaining the same exchange curve is generally unjustified, since the available proper time changes.

The excess in $h^2$ above radiation is $`\lambda b^{-4}\int_1^b m(y)\,dy/E_i`$. It can vanish identically, for example at $M=0$. Here is the sharp alternative. Let $d$ be the one-body dimension without flavor and let $k$ be the first $`0\le j<d`$ for which $M^{1/2} R^j P_L\ne0$.

* If there is no such $j$, Cayley–Hamilton implies that $M$ vanishes on the entire $R$-invariant span of the inputs. They evolve there by $R$ alone, giving $F=1$ exactly.
* Otherwise the excess is strictly positive at **every** $b>1$, even after a perfect return. Its launch order is $2k+1$. More precisely, with $`\|\cdot\|_{\rm HS}`$ the Hilbert–Schmidt norm,

```math
 F(b)-1=
 \frac{\|M^{1/2}R^kP_L\|_{\rm HS}^2}
 {N E_i (k!)^2 (2k+1)h_i^{2k}}\,
 (b-1)^{2k+1}+O((b-1)^{2k+2}).
```

To see this, expand $M^{1/2} U P_L$ in time-ordered products near launch. A factor $M$ acting after fewer than $k$ consecutive factors $R$ kills the input. The first surviving term is $(-i\sigma)^k M^{1/2}R^kP_L/k!$ since $1/b=1+O(\sigma)$. Squaring its norm gives $N m$ to leading order. Integrate $F'=m/E_i$ using $b-1=h_i\sigma+O(\sigma^2)$. Monotonicity of $F$ keeps the excess positive. The integer $k$ measures accessibility by matrix powers, so destructive interference matters as well as the graph of links. An initially massless input coupled directly into a massive state gives a cubic onset.

### A price for reaching storage

A stronger lower bound needs information about the device. Suppose a projector $P$ onto storage obeys $P P_L=0$, $[P,M]=0$ and $`M\ge \mu_* P`$ with $`\mu_*>0`$. Define $`\kappa=\|P R(I-P)\|>0`$, $p_S=[P]$ and $\theta=\arcsin\sqrt{p_S}$. Cauchy–Schwarz on the two components of each orbital, then over orbitals, gives

```math
 |(p_S)_\sigma|\le\frac{2\kappa}{b}\sqrt{p_S(1-p_S)},\qquad
 |\theta_\sigma|\le\kappa/b .
```

The integrated angle bound extends to the endpoints by continuity, or by clipping the angle away from both endpoints before integrating. Consequently $\theta(B)\le\kappa(1-1/B)$ for $B\ge1$. At earlier scales $a\le B$ it obeys $`\theta(a)\ge[\theta(B)-\kappa(B-a)]_+`$ because $|d\theta/db|\le\kappa/(b^2 h)\le\kappa$. Integrating the energy forced by that lower envelope gives

```math
 \boxed{F(B)-1\ \ge\
 \frac{\mu_*}{E_i\kappa}
 \left(\frac{\theta(B)}2-\frac{\sin(2\theta(B))}{4}\right).}
```

Here $`[x]_+=\max(x,0)`$. The required interval fits after launch since $\theta(1)=0$. The same speed limit bounds all subsequent loss of angle by $\kappa/B$. These are sufficient bounds for the stated storage assumptions. A high occupation does not itself ensure faithful transmission of one chosen sign.

## 4. Three readings exclude two alternative mechanisms

For exact scales $`a<c`$, compute the two numbers
$$
 D(a,c)=\frac{F(c)-F(a)}{c-a},\qquad
 W(a,c)=3\frac{F(a)/a-F(c)/c}{c^3-a^3}.
$$
The first averages $m/E_i$ over scale. The second averages $3v_i p/(H_0 E_i)$ over the volume variable $b^3$, since conservation gives $d(F/b)/d(b^3)=-v_i p/(H_0 E_i)$. The latter statement holds for any separately conserved homogeneous replacement of the lattice.

On consecutive intervals $(x,y),(y,z)$ a **drop in $D$** excludes permanent storage. A **rise in $W$** excludes a barotropic replacement of the excess with decreasing density and nondecreasing pressure as a function of density. Indeed its pressure would decrease or stay fixed as volume grew. This includes a regular separately conserved single fluid with $\rho+p\ge0$ and $dp/d\rho\ge0$. Only three readings in total are needed. The two tests use the same data transformed in two ways.

### A rigorously separated example

Replicate an independent two-state cell on every site, with ordered basis $L,S$, input $L$ and
$$
 M=\omega |S\rangle\langle S|,\quad
 R=\omega(I+X),\quad X=|S\rangle\langle L|+|L\rangle\langle S|,
 \qquad \omega=E_i=200,\quad \lambda=1 .
$$
Both matrices are positive semidefinite. This example isolates exchange in a cell and does not require transport to a neighboring cell. Take $u=\omega\sigma$, $T=\pi/\sqrt5$, and use $x,y,z$ equal to the scales at $u=T/2,3T/2,5T/2$.

1. Throughout these readings $`b\le e^{\pi/80}<B=25/24`$. At frozen $b=1$ the storage probability is $`p_0(u)=(4/5)\sin^2(\sqrt5\,u/2)`$ by diagonalizing the two-state Hamiltonian. Removing the common phase of $I/b$, the generator difference in $u$ is $(1/b-1)X$. The norm difference between unitary evolutions is at most the integrated generator difference, by differentiating their relative unitary. The change of a projector probability is bounded by the vector distance for normalized vectors, since the probability change is at most $\sqrt{1-|\langle\psi|\phi\rangle|^2}$. Thus the true $m/E_i$ differs from $p_0$ by at most

```math
 \int_0^u(1-1/b(v))\,dv
 \le\frac{\sqrt5\,u^2}{2\omega}
 \le\frac{\sqrt5\,\pi^2}{320}<\frac7{100}.
```

2. The frozen averages in $u$ are $A_\pm=2/5\pm4/(5\pi)$ in the first and second interval respectively. Averaging over scale weights them by $db/du=bh/\omega$. From §3, $h_i/b^3\le h\le h_i$, so the maximum to minimum weight ratio is at most $B^3$. Applying this bound to the nonnegative frozen profile and then adding the uniform error gives
$$
 D(x,y)\ge B^{-3} A_+-7/100>1/2,\qquad
 D(y,z)\le B^3 A_-+7/100<1/4 .
$$

3. Algebraically,
$$
 W(a,c)=\frac{3(F(a)-aD(a,c))}{ac(a^2+ac+c^2)} .
$$
Using $1\le F(a)\le a$, this yields
$$
 W(x,y)<1/2,\qquad
 W(y,z)>(1-B/4)/B^4>0.628 .
$$
These inequalities concern interval averages. They apply to any proposed interpolation through the same three readings.

4. Both scale gaps are at least $\pi/(200 B^2)>1/80$. With scales and background fixed, absolute error $\epsilon$ in each transformed reading $F$ changes either difference of consecutive averages by less than $320\epsilon$. For $W$ use $c^3-a^3\ge3(c-a)$. Thus **both exclusions survive $\epsilon\le1/3000$**, even for adversarial errors. This gives a tolerance in the transformed data, without assigning a measurement uncertainty to $b,h$ or a probability to this model.

The [independent numerical integration](check.py) advances the coupled state and scale in $u$, checking normalization and the work integral at every step. It also checks the final rational inequalities with $\pi<22/7$, $\sqrt5<9/4$ and $e^x\le1/(1-x)$ for $0\le x<1$.

| Consecutive scales from integration | Rest energy average $D$ | Scaled pressure average $W$ |
|---|---:|---:|
| 1.007835962 to 1.023411874 | 0.655640 | 0.319902 |
| 1.023411874 to 1.038866311 | 0.139275 | 0.768549 |

Run `python check.py` with standard Python 3 and assertions enabled. [Results](results.txt) include step refinement and estimated error thresholds at the integrated scales. The proof above uses no numerical integration. Reversible classical exchange or a more general fluid with additional internal state could also give such a reversal. The argument needs a known background and separate conservation of the excess.

### The same discriminator at the high-frequency crossing parameters

The above effect survives with much weaker mixing. Use the two-state evolution of [the transfer calculation](../solve.py) started in $L$, with

```math
 M/\omega=\rho_* |S\rangle\langle S|,\qquad
 R/\omega=(|L\rangle+e|S\rangle)(\langle L|+e\langle S|),\qquad
 \rho_*=1/2,\quad e=1/50,\quad E_i=\omega=10^6 .
```

The calculation below applies for every $0<\lambda\le1$. It concerns the **first small oscillation after launch**, well before the main transfer. A high final occupation can coexist with a detectable early reversal.

Set $`g=\sqrt{(1-e^2-\rho_*)^2+4e^2}`$, $T=\pi/g$ and again take the scales at $u=T/2,3T/2,5T/2$. Since $`1/2<g<0.51`$, $u\le5\pi$, $h_i<9/4$ and $`b<B=1.00004`$. Freezing $b$ at 1 gives storage probability $p_0=(4e^2/g^2)\sin^2(gu/2)$. The same integrated generator bound now limits the probability error by
$$
 (1+e^2)h_i u^2/(2\omega)<0.0003 ,
$$
since $`\|R/\omega\|=1+e^2`$. Write $A_\pm=(4e^2/g^2)(1/2\pm1/\pi)$ for the frozen averages. As $`m/E_i=\rho_* p_S`$, the scale-weight bounds give

```math
\begin{aligned}
 D(x,y)&\ge \rho_*(A_+/B^3-0.0003)>0.0023,\\
 D(y,z)&\le \rho_*(A_- B^3+0.0003)<0.00075,\\
 W(x,y)&<0.9977,\qquad
 W(y,z)>(1-0.00075B)/B^4>0.999 .
\end{aligned}
```

Each scale gap exceeds $2\pi/(g\omega B^2)>10^{-5}$. Hence perturbing each $F$ by at most $10^{-9}$ at fixed scales changes either comparison by less than $0.0004$, enough to leave both strict. The rational checks in [the script](check.py) use the stated coarse bounds. Resolving such a short interval with that transformed precision would be demanding. A coarse record of the later crossing alone need not resolve this effect.

## 5. Which information is missing?

The mean source loses all signs. Fluctuations can retain some of them. For any Hermitian flavor-blind one-body observable $A$ let $A_t=U^\dagger A U$. In an occupied Slater determinant the variance of its many-body sum is the sum of squared matrix elements from occupied to unoccupied orbitals. Indeed the part orthogonal to the determinant consists of mutually orthogonal single replacements. Subtracting the all-same-sign variance therefore gives

```math
 \mathrm{Var}_{s}(\widehat A)-
 \mathrm{Var}_{\rm same}(\widehat A)
 =\sum_{j,k\,:\,s_j\ne s_k}
 |\langle L_j|A_t|L_k\rangle|^2 .
```

For a separate eight-site ring take $M=0$ and $R=3I+(T_{\rm site}+T_{\rm site}^\dagger)/2$ on the $L$ block, where $T_{\rm site}$ shifts by one site. At launch the energy variance divided by $N$ is zero for identical signs and $1/2$ for alternating signs. Both give the same exact homogeneous mean expansion. A model coupling the metric to fluctuations, a local completion of these matrices, and a measurement backreaction law each need additional physics. The action in §1 supplies none of these.
