# When does a finite record force a relativistic energy law?

**Daniel John Murray · The Bounded Observer · R152 · 25 December 2026 · Research draft**

[Explore the two directions](index.html) · [Physical requirements](Channels.md) · [Uncertain readings](Noise.md) · [Lean proof for six states](Channels.lean) · [Reproduce](Checks.md)

A mirror recoils when it reflects a pulse. Measure the ratio of returned to incoming momentum. Now prepare the recoiled mirror and send the pulse back, reversing the exchange. Ask how much the reader at one end needs to know about the preparation at the other end.

**Suppose both ratios can be scored exactly in the mean using a fixed finite record across that separation.** Under the collision assumptions below, a continuous strictly convex energy curve must then have the relativistic square-root form. In fact a single product of two functions of state suffices for either ratio. R151 assumed this factorization. Here it follows under a weaker condition on the two tables.

There is an exact alternative. For any other curve, one direction admits tables of **every size with every row independent**, all inside the same two ranges of momentum. A finite display by itself puts no limit on this. A [worked counterexample](Channels.md) uses a finite processor that consults the settings repeatedly. It averages at most six attempts and escapes the conclusion.

## 1. Set up a test

Assume one body has energy $E(t)$ at signed momentum $t$ on an open interval. Energy and momentum add and are conserved. The body stays on the same branch with no unrecorded heat, support, radiation or other energy transfer. The signals have energy $Rp$ at momentum $p$ and energy $-Lq$ at momentum $-q$, for positive $p,q$ and fixed $`L<0<R`$. Assume $E$ is strictly convex and every secant slope lies strictly between $L$ and $R$. Define

$$
X(t)=E(t)-Lt,\qquad Y(t)=E(t)-Rt,\qquad g=R-L.
$$

Then $X$ increases, $Y$ decreases and $Y$ as a function of $X$ is strictly convex. Indeed the negative of its secant slope is $(R-w)/(w-L)$, decreasing strictly in the energy secant slope $w$.

For an exchange $i\to j$ with $`t_i<t_j`$, conservation gives $gp=X_j-X_i$, $gq=Y_i-Y_j$. Assume the opposite exchange exists, with incident momentum $-q$ and outgoing $p$. Write its table with the indices transposed to align the entries.

$$
S_{ij}=\frac{q}{p}=\frac{Y_i-Y_j}{X_j-X_i},\qquad
T_{ij}=\frac{p}{q}=\frac{1}{S_{ij}}.
$$

These are **entrywise reciprocals**. Conservation fixes the amounts if the events occur. A physical experiment must establish that the channels exist, the same states can be matched and the gains can be read without a bias from missing trials. Computing $1/S$ on a laptop supplies the mathematical table but proves nothing about a return instrument.

Make a rectangular table with all starting momenta below all final momenta. Its rank is the number of independent rows, or equivalently the fewest terms in a sum of products $a_\ell(i)b_\ell(j)$ reproducing every entry. Unknown nonzero row and column calibrations preserve rank. Use ordinary real rank throughout.

**A physical route to the hypothesis.** If the only influence of $i$ available to a reader given $j$ is a single record with $d$ possible values, then any integrable score has mean $`\sum_{\ell=1}^d P(\ell\mid i)\,h_\ell(j)`$. Its rank is at most $d$. A quantum record of dimension $d$ gives at most $d^2$ by expanding the density operator in a real Hermitian basis. Count all shared resources and score every trial. The two scores may use different devices. These are sufficient conditions for finite rank **if** the scores are unbiased for the proposed gains. Bounded memory, finitely many displayed digits and measuring the two momenta separately do not supply that last premise. See [the instrument analysis](Channels.md).

## 2. A dichotomy on an interval

**Written theorem.** Exactly one of the following holds under the stated energy assumptions.

1. There are constants $A,B,K$ with $K>0$ and $(X-A)(Y-B)=K$ throughout, with $X>A$ and $Y>B$. Both tables have rank one on every nonempty separated rectangle.
2. There are fixed separated open subintervals $`U<V`$ and a fixed choice of $S$ or $T$ such that for **every** $d\ge1$ and **any** $d$ distinct momenta in $U$, some $d$ momenta in $V$ give a nonsingular table in that direction.

**Proof.** On a later interval $V$ consider the graph of $Y$ against $X$ and its inverse. If both are rational functions there, their composition is the identity on an interval, so it is the identity as a rational function. Both have degree one by the degree argument in Section 3. They are fractional linear. Strict convexity excludes an affine line.

If no single fractional linear function covers the whole branch, some open interval $V$ with room on its left must already fail. Otherwise all such nested intervals agree by uniqueness on three points and give one function throughout. On that $V$ either $Y(X)$ or $X(Y)$ is not rational. Choose any earlier open $U$ with a gap. For the first case take distinct $i$ in $U$. If the rows of $S$ on $V$ were dependent, some nonzero coefficient vector $c$ would give

$$
\sum_i c_i\frac{Y_i-Y}{X-X_i}=0,\qquad
Y=\frac{\sum_i c_iY_i\prod_{k\ne i}(X-X_k)}
{\sum_i c_i\prod_{k\ne i}(X-X_k)}.
$$

The denominator is a nonzero polynomial by evaluation at an $X_i$ with $c_i\ne0$. After common factors are cancelled, continuity fills all removable holes and excludes poles in $V$. This contradicts the choice of $V$. For the inverse case exchange $X,Y$ and use $T$. Independent row functions mean the column vectors span all of $\mathbb R^d$, since a proper span has a nonzero annihilator. Choose a basis among them and sort the selected columns.

It remains to identify the fractional linear case. Completing the product gives $(X-A)(Y-B)=K$. Decrease forces $K>0$ and positive curvature forces $X>A$. Therefore $S_{ij}=K/[(X_i-A)(X_j-A)]$ and both ranks are one. This proves the dichotomy. Substituting $X,Y$ gives

$$
\boxed{\displaystyle E(t)=\frac{A+B}{2}+\frac{R+L}{2}t+
\sqrt{K+\left(\frac{R-L}{2}t+\frac{B-A}{2}\right)^2}.}
$$

**Consequence.** Even a sublinear bound on the maximum rank in both directions along unbounded square sizes suffices. No fixed dimension was necessary. A nonconforming branch needs at least $d$ classical record values or $\lceil\sqrt d\rceil$ quantum dimensions for the hard $d$ by $d$ table under the one-record assumptions. It need not require $d$ bits. This is an exact-mean lower bound. Small singular values may be impossible to resolve.

The rank-one law is achievable as an abstract score on compact intervals. Write a positive bounded gain as $a(i)b(j)$. Send a bit with probability $a(i)/\max a$ of one and pay $(\max a)b(j)$ on one, zero otherwise. Do likewise separately for the inverse. This presumes calibrated local probabilities and payoffs. It cannot establish that matter implements them.

## 3. What finitely many states can force

Take $N$ distinct ordered momenta and positive integers $r,s$. Assume $N\ge rs+2$. Use these two tests only.

| Table | Rows | Columns | Rank at most |
|---|---|---|---:|
| $S$ | First $r+1$ states | All later states | $r$ |
| $T$ | First $s+1$ states | All later states | $s$ |

**Written theorem.** At most $\min(r,s)-1$ of the states need to be removed for all others to satisfy one common square-root law of Section 2. Nothing is inferred at unsampled momenta.

**Interpolation.** Take a nontrivial dependence $c$ among the first $r+1$ rows of $S$. With products over these same rows, define

$$
P(z)=\sum_i c_iY_i\prod_{k\ne i}(z-X_k),\qquad
Q(z)=\sum_i c_i\prod_{k\ne i}(z-X_k).
$$

Both degrees are at most $r$. At all sampled points $P(X_i)=Y_iQ(X_i)$. At row points this is direct, including the case $c_i=0$. At column points it is the dependence with denominators cleared. The columns are nonempty and all gains are positive, so there are at least two nonzero coefficients. At both corresponding points $Q$ is nonzero and the values of $Y$ differ.

Cancel a common divisor of maximal degree $h$. The resulting coprime fraction $f$ is nonconstant of degree $m$ between one and $r-h$, where degree means the larger degree of numerator and denominator. It gives $Y_i=f(X_i)$ except possibly at the roots of the cancelled factor. There are at most $r-m$ exceptions. Repeat with the reverse table to obtain $g_0$ of degree $n$ giving $X_i=g_0(Y_i)$ except at most $s-n$ times.

**Fixed points.** On the common good set, $g_0\circ f$ fixes at least

$$
N-(r-m)-(s-n)>mn+1
$$

distinct points. The surplus is at least $1+(r-1)(s-1)-(m-1)(n-1)\ge1$. Composition has degree $mn$. To see this, homogenize each coprime pair to its map degree. The pair cannot vanish together at any complex projective point, including infinity since at least one leading coefficient is nonzero. Substituting the first pair in the second therefore gives forms of degree $mn$ with no common projective zero, hence no common nonconstant factor. A degree $mn$ rational function distinct from the identity has at most $mn+1$ finite fixed points by clearing the denominator. We have more, so the composition is the identity. Hence $mn=1$ and both maps are mutually inverse fractional linear maps.

The two exception lists now coincide exactly. A finite pair is on one graph if and only if it is on the inverse graph. At most $\min(r,s)-1$ states are exceptional. There are at least three good points. They cannot be collinear by strict convexity. The fractional linear graph thus has the form $(X-A)(Y-B)=K$. For its first three good points, write $u=S_{12}>v=S_{23}>0$. Then $Y_2-B=u(X_1-A)=v(X_3-A)$, so $(u-v)(X_1-A)=v(X_3-X_1)>0$. This proves $K>0$ and places the entire good set on the positive branch.

**Sharp exception count.** Start with $Y=1/X$ on positive distinct sites. Move exactly $\min(r,s)-1$ ordinates by sufficiently small nonzero amounts to preserve strict decrease and strict convexity of the sampled chords. Each altered site affects a single row or a single column in a separated block. The rank of either table increases by at most one per site. Any other fractional linear curve can contain at most two unchanged points, fewer in total than the original fit because $N\ge2(\min(r,s)-1)+3$. This is a finite construction. Fixed small smooth perturbations also change other points when sampled more densely.

### A six-state example that can be checked by hand

Set $r=s=2$. Six states suffice for five to fit. Five cannot give the analogous four. Take $`1<X<2`$ and $Y=(3-X)^2$. Then $S_{ij}=6-X_i-X_j$ has rank at most two. Every separated table on five states has at most two rows or two columns in either direction. Yet no four states lie on a fractional linear graph, since substituting the parabola into the graph equation gives a nonzero polynomial of degree at most three. On six states the reciprocal three by three table is nonsingular. More generally its rows have distinct simple poles. Clearing the denominators of a dependence at $d$ columns gives a polynomial of degree at most $d-1$ with $d$ roots. Evaluating at each pole after clearing forces every coefficient to vanish. This gives the full reverse rank in the [interactive example](index.html).

There is a short separate proof at six. Divide each entry by the product of the corresponding first-column and first-row entries divided by the corner. The normalized table has first row and column one. Write its lower square as $a,b,c,d$ in row order. If this table and its entrywise reciprocal both have determinant zero, put

$$
D=(a-1)(d-1)-(b-1)(c-1),\qquad
T_0=(1-a)(1-d)bc-(1-b)(1-c)ad.
$$

Both vanish. Direct expansion gives

$$
(a-b)(a-c)(b-1)(c-1)=(ab+ac-a-bc)D-(a-1)T_0.
$$

Each zero factor together with $D=0$ forces two equal rows or two equal columns. In the original table those lines are proportional. With two proportional rows, all three column states lie on the fractional linear graph through those two starting states obtained by clearing their gain ratio. Strict convexity ensures the proportionality factor differs from one. Interchange rows and columns for the other case. [Channels.fiveOfSix](Channels.lean) checks this bilinear equation from normalized determinants and the scaled secant equations. The physical assumptions, the positive branch argument and the general proof are written mathematics.

**A second signal speed.** If the same six states fit both tests for two candidate outgoing slopes $R,R'$ with $L$ fixed, the two good sets overlap in at least four points. On the overlap $X$ stays fixed, while $Y'=Y-(R'-R)(X-Y)/(R-L)$ is a sum of a fractional linear term and a linear term in $X$. For $R'\ne R$ it has a nonzero linear part and a nonzero pole coefficient since $R'>L$. Agreement with a fractional linear function on four sites would make the two identical by clearing denominators to a polynomial of degree at most three. That is impossible with both a pole and linear growth. The same overlap works for equal caps $r=s\ge2$ at $N\ge r^2+2$.

## 4. What would change our minds?

* **One direction alone fails.** The parabola fits the forward cap on the whole interval. To recover the theorem, justify the reverse reading too. Requiring a single noisy score and its literal inverse to be unbiased would instead force zero noise, as shown [here](Channels.md).
* **An experimental rejection can be finite.** Fix the cut and the cap before taking readings. Test the return calibration and missing trials. For cap two, a resolved nonzero three by three determinant in either direction rejects that cap. A tested four-point failure surviving every one-state deletion also contradicts the exact two-way cap if the collision model holds. [Noise analysis](Noise.md) gives conservative finite bounds with sharp worst-case exponents for determinant and uniform fit tolerances. An unresolved determinant does not certify a rank.
* **A continuum in four directions is a separate step.** R151 shows how the one-dimensional conclusion on all parallel lines in three independent directions and one direction mixing all three gives a single tilted massive law. It requires a connected open momentum domain, $C^3$ energy, positive definite Hessian and a fixed pair of signal slopes across each parallel family. The four directions need not share a calibration. No spatial inner product is assumed. The rank hypothesis has to be justified on each line. This argument supplies neither the observers' common signal slopes nor a dynamics for the interactions.
* **The next physical question** is whether a source and a recoiling detector in the same dynamics can realize the required separated scores. An impulse programmed using both momenta may already carry the answer. Even a shared acceptance probability proportional to $pq$ can make *both* score totals low rank for any branch. Audit all starts, failures, retries and auxiliary signals before attributing a low rank to nature.

## Context

The divided-difference matrices here belong to the classical Loewner approach to rational interpolation. Background includes [Anderson and Antoulas on rational interpolation and realization](https://researchportalplus.anu.edu.au/en/publications/rational-interpolation-and-state-variable-realizations/) and [Mayo and Antoulas on generalized realization](https://www.sciencedirect.com/science/article/pii/S0024379507001280). The arguments above are self-contained. The proposed application uses the two reciprocal recoil tables, tracks cancelled sample points and separates conditional from unconditional readout. No priority claim is made. All new examples here are synthetic.
