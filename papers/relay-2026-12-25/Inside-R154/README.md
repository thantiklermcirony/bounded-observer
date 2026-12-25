# Can a threshold fix the geometry of waves and matter together?

**Daniel John Murray · The Bounded Observer · R154 · 25 December 2026 · Research draft**

[Run the tests](index.html) · [Predict a missing beam pair](Six.md) · [Individual particles](Split.md) · [Scattering and a countermodel](Contact.md) · [Detector acceptance](Evidence.md) · [Lean](Pair.lean) · [Verification](Checks.md)

Two beams meet. Turn up their momenta until there is just enough energy to create a specified pair of particles. Now increase one beam by a small fraction of its momentum and decrease the other by the same fraction of its own momentum. The total momentum changes. Compare the new energy with what it takes to create the pair **at the new momentum**.

**The hypothesis is that neither choice of which beam to increase leaves energy to spare.** It concerns momenta of individual quanta. Changing the number of quanta or attenuating a classical intensity would be a different operation.

Under the assumptions below this one comparison across directions fixes both a quadratic wave cone and a relativistic energy threshold. It also predicts the size of the deficit for every finite change. The derivation uses no prior distance, isotropy, differentiability, boost rule, photon statistics or upper bound on memory.

There are two catches. Conservation and stability allow this comparison to fail. Even passing every comparison fixes the **combined** energy at onset. We give a counterexample in which each particle obeys a different motion law. A [second test with two independent events](Split.md) resolves that ambiguity up to specified offsets.

## 1. Assumptions and result

Work in a finite-dimensional real vector space of additive momenta. Energies also add. The beam energy $W(p)$ is positive off zero and positively homogeneous of degree one for every input scale used. No direction-independent speed is assumed. The target channel has a finite convex threshold $F(P)$ for every total momentum, with $M=F(0)>0$. This can be the minimum of the sum of two convex free energies over all ways of splitting $P$. Any material background, recoil reservoir, missing particle or binding channel must either be included or excluded by the setup. A threshold is a kinematic edge. It can have zero event rate exactly at the edge.

For **all** nonzero $p,q$ satisfying $W(p)+W(q)=F(p+q)$ require, for $|h|\le1/3$,

$$
(1+h)W(p)+(1-h)W(q)\ \le\ F((1+h)p+(1-h)q). \tag{1}
$$

We take this as a statement about the full kinematic surface, including arbitrarily fine variations. A laboratory capable of reaching only a few points could disprove (1) but cannot certify it everywhere. The fraction one third is a convenient sufficient range for the proof.

**Theorem.** These conditions are equivalent, within the class above, to the existence of a linear form $w$ and a positive definite symmetric bilinear form $G$ such that

$$
\boxed{\quad W(P)=w(P)+\sqrt{G(P,P)},\qquad
 F(P)=w(P)+\sqrt{M^2+G(P,P)}.\quad} \tag{2}
$$

Positivity requires $|w(P)|<\sqrt{G(P,P)}$ for nonzero $P$. The same waves select the same $w,G$ in every tested channel. Different channels can have different $M$. The comparison does not set the mass scale.

**A quantitative prediction.** At any true threshold write $P'=(1+h)p+(1-h)q$ and $E'=(1+h)W(p)+(1-h)W(q)$. The model predicts

$$
[F(P')-w(P')]^2-[E'-w(P')]^2=M^2h^2. \tag{3}
$$

A sign test becomes an equality at other settings. A measured positive excess $E'-F(P')$ beyond uncertainties would already refute (1) for that edge. The conversion from an energy deficit to (3) needs an independently determined tilt. Fitting the measurement with (2) first could conceal the discrepancy.

## 2. Opposing rays determine one line

Fix any nonzero vector $n$ without normalizing it. Write $w(n)=[W(n)-W(-n)]/2$ and $c(n)=[W(n)+W(-n)]/2$. At this stage $w$ is odd and $c$ even. Both scale positively and $c(n)>0$. Suppress $n$ in these two symbols and put $f(t)=F(tn)$.

Where $f(t)>W(tn)$ there are two positive amounts $a,b$ giving a threshold with momenta $a n,-b n$,

$$
t=a-b,\quad f(t)=w t+c(a+b),\quad U(t)=f(t)-wt>0.
$$

Changing the amounts as in (1) adds $h(a+b)$ to total signed momentum. The energy change per momentum added is

$$
v(t)=\frac{(w+c)a+(w-c)b}{a+b}
=w+\frac{c^2 t}{U(t)}.
$$

Thus (1) means the line with this slope through the threshold lies below $f$ locally on both sides. Convexity extends that support to every other $s$, giving $f(s)-f(t)\ge v(t)(s-t)$. A violation farther away would give one arbitrarily close by convex interpolation.

**What can be observed?** If phases are proportional to momentum and energy in the same action units, $v$ is the speed of the interference pattern along the measured coordinate. For differentiable particle energies with an interior smooth minimum, their two group velocities agree at threshold and the component along $n$ is $f'(t)$. Varying the momentum split gives the first equality, varying the total gives the second. These facts alone do not identify either velocity with the pattern speed. Under (1) that identification follows. The energy argument itself works without observing coherent fringes.

### Finite comparisons and the continuum limit

Let $D(t)=U(t)^2-c^2 t^2$. A direct identity at $s,t$ is

$$
D(s)-D(t)=
2U(t)[f(s)-f(t)-v(t)(s-t)]
+[U(s)-U(t)]^2-c^2(s-t)^2 .
$$

Apply the support inequalities in both orientations. The absolute change in $D$ is at most $c^2(s-t)^2-[U(s)-U(t)]^2$. On a uniform grid of $N$ intervals from zero to $T$ the sum is at most $c^2 T^2/N$. For arbitrary $N$ it follows that $D(T)=M^2$. This is an elementary subdivision argument with no derivatives. [Pair.grid, Pair.flat and Pair.wholeRay](Pair.lean) check the argument for nonnegative parameters on a whole ray given support and positivity. Use $-n$ for the other orientation.

The existence of both beams everywhere need not be assumed separately. The component of $f(t)>W(tn)$ containing zero is open by continuity. On each compact subinterval from zero within it the grid proof applies. At a finite endpoint the formula $f=wt+\sqrt{M^2+c^2t^2}$ still gives a strict gap by $M>0$, contradicting maximality. This continuation and the reduction to support are written steps.

**Finite error.** If each end of a comparison allows a positive energy excess at most $e/U$ using that end's own $U$, add $2e$ to the absolute change bound for that interval. Hence $|D(T)-D(0)|\le c^2T^2/N+2\sum e_i$ on a uniform grid when each interval has its own allowance. Every comparison used in a finite certificate must be checked or otherwise justified. Finer sampling can amplify errors. [Pair.workError](Pair.lean)

For slopes $+1,-1$ we have $D=4ab$. The familiar constant threshold product is a consequence here. [The detector calculation](Evidence.md) shows how a cutoff can create an apparent 10.45% drift in that product even when it is constant in the underlying model.

## 3. The point where a spatial metric enters

For every vector $P$ we now have $F(P)=w(P)+\sqrt{M^2+c(P)^2}$. Its right directional derivative at zero is $w(P)$ by direct substitution. Convexity makes this function subadditive, by comparing $F(t(P+Q))$ to the average of $F(2tP)$ and $F(2tQ)$ and taking the limit. Oddness gives the reverse inequality. Thus $w$ is linear. The unit ball of $c$ is the convex sublevel set $F-w\le\sqrt{M^2+1}$. Together with positivity, evenness and homogeneity this gives a norm. Explicitly, normalize two nonzero vectors by $c$, take the convex combination with weights proportional to their lengths and rescale. This gives the triangle inequality.

**Every norm still works for head-on comparisons alone.** An inference of an inner product here would be premature.

### Why angled tests force a parallelogram

For $x,y$ put

$$
K(x,y)=[c(x)+c(y)]^2-c(x+y)^2,\qquad J(a)=K(x,ay)/a,\quad a>0.
$$

The triangle and reverse triangle inequalities give $0\le J(a)\le4c(x)c(y)$. If $K(x,ay)=0$ for any positive $a$, it vanishes for every positive $a$. For a smaller coefficient use the triangle inequality to recover the original endpoint. For a larger one, express the original endpoint as a convex combination of $x$ and the enlarged endpoint. Any strict saving would contradict equality. Zero vectors are included in this trivial case.

Otherwise the pair $x,ay$ scaled by $\lambda=M/\sqrt{K(x,ay)}$ lies exactly at threshold. For $1\le a,b\le2$ take $h=(a-b)/(a+b)$. The changed pair is $`\lambda\,2a/(a+b)`$ times $x,by$. Subtract the linear tilt on both sides of (1) and square the nonnegative quantities. The result is

$$
\left(\frac{2a}{a+b}\right)^2 K(x,by)\le K(x,ay),\qquad
4ab J(b)\le(a+b)^2 J(a).
$$

The same comparison in reverse starts from the independently calibrated threshold for $x,by$. Thus

$$
|J(b)-J(a)|\le c(x)c(y)(b-a)^2.
$$

Subdivide $[1,2]$ into $N$ equal parts. The total change is at most $c(x)c(y)/N$, so $K(x,2y)=2K(x,y)$. Replace $x$ by $x-y$ and expand,

$$
c(x+y)^2+c(x-y)^2=2c(x)^2+2c(y)^2.
$$

This argument also gives a finite precision target. If the absolute difference of the two sides of the parallelogram law is $d$, then on the grid for $x-y,y$ the sum of the absolute changes of $J$ is at least $d/2$. A resolved value above the allowed total $c(x-y)c(y)/N$ requires a failed comparison. Add measurement uncertainty before rejecting. The pointwise energy comparison is stronger than a claim about apparent equal rates.

[Pair.scaledThreshold, Pair.doubling and Pair.cone](Pair.lean) check the steps from the rescaled inequality and norm properties through to the parallelogram identity on a real module. The proof for zero gap and the physical scaling into that inequality are written.

### Geometry and converse

Set $G(x,y)=[c(x+y)^2-c(x-y)^2]/4$. Evenness gives symmetry. The parallelogram law gives $G(x+z,y)+G(x-z,y)=2G(x,y)$. Taking half-sums and half-differences proves additivity, also checked in [Pair.polarAdd](Pair.lean). Rational scaling follows and continuity gives real linearity. The diagonal is $c(x)^2$, so the form is positive definite. This is the classical [Jordan–von Neumann characterization](https://doi.org/10.2307/1968653). Here the experimental question is why the parallelogram law would hold.

Conversely (2) gives $K(p,q)=2[c(p)c(q)-G(p,q)]$. Reweighting multiplies this by $(1+h)(1-h)$. It starts at $M^2$, so the squared deficit is exactly (3), proving (1). The operational test and a quadratic wave cone with its matched pair threshold are equivalent under these hypotheses.

## 4. A finite prediction

[Six beam settings](Six.md) let us withhold one pair from fifteen. In the synthetic design, fourteen reciprocal threshold products fix the fifteenth at **1.845**. Two independent inequalities still exclude a shift of 1% in either direction with 0.1% relative uncertainty on every entry, even allowing extra spatial dimensions. This result uses no supplied angles and no clock synchronization. Each beam needs a consistent momentum multiplier across trials. An independent test must withhold the last observation through calibration and model selection.

## 5. Three ways to be fooled

**Looking only along lines.** Let $W(x)=|x_1|+|x_2|$, $F(x)=\sqrt{1+W(x)^2}$. Two identical particles of energy $F(2p)/2$ have this threshold by convexity. Every head-on test passes. Set $x=(1,1)$ and $y=(-2,0)$. The squared gap $K$ is 12. At $h=1/3$ it rises to $128/9$. Scale both initial inputs by $1/\sqrt{12}$ to start exactly at threshold. The changed input leaves about **0.08318** units of energy available at its new momentum. The [numerical checks](check.txt) also cover 5,850 comparisons on a tilted quadratic cone.

**Counting only closed cycles.** A positive excess can be paid for by the beams. The [counterexample and two-channel calculation](Contact.md) exhibit a stable nonlinear dispersion, an allowed transfer of $9/1450$ into a work store and strictly negative net work on every nontrivial closed momentum cycle of the specified kind. Conservation, convexity and a ban on free cyclic gain are weaker than (1).

**Seeing the right total and assuming the right parts.** Even positive, convex, subluminal particle energies need not be determined by their joint minimum. [A crossed pair test](Split.md) forces the individual square-root laws up to equal and opposite energy and momentum offsets. Its explicit rival passes the full threshold comparison at every momentum and fails the second test almost everywhere on the line.

## 6. What the result joins

R146 used a finite Hermitian first-order wave generator and protection against specified decay channels. R151 used a product rule for recoiling mirrors. R152 tried to justify that product by limiting the record used to score the gains. R153 shows why aiming and reading are separate physical problems. Here even the combined threshold comparison is about a different experiment. We use the available energy surface. If both of the present tests succeed, the R151 mirror comparisons follow on each line of the resulting massive branches wherever a reflection exists. The existence of a good source and readout remains independent.

The spatial inner product obtained in (2) coexists with a different spacetime law. For example, the energy cost at low momentum after subtracting the tilt is $M+G(P,P)/(2M)$ to second order, whereas the exact cost is the square root. The Euclidean approximation can be excellent. The unsupported step would be to grant an inner product to an arbitrary observer's coordinates at the start, or to export the low-energy quadratic cost to all momenta.

The equality of final velocities at an interior threshold is known even in quite general kinematics. Compare [Baccetti, Tate and Visser](https://arxiv.org/abs/1111.6340). Nonstandard dispersions can change threshold sharing, as discussed by [Mattingly, Jacobson and Liberati](https://arxiv.org/abs/hep-ph/0211466). The present derivation asks what follows if the two incident fractions can be redistributed according to (1). No priority claim is made.

**Open physical question.** Why should arbitrary threshold beams in our world meet (1)? It is an independently testable selection rule, equivalent here to substantial physical structure. For example, a coherent source could have a zero amplitude for conversion even where excess energy is available. A null event on its own is inconclusive. The [apparatus study](Evidence.md) and [interaction model](Contact.md) give independent examples of how that inference can fail. No measured confirmation of the selection rule, origin of the particle spectrum, gravity law or complete microscopic dynamics is claimed.
