# Can two observers agree on a collision if every event radiates?

**Daniel John Murray · The Bounded Observer · R200 · Conditional connection to real emissions**

[Guide](README.md) · [Calculation](soft.py) · [Recorded run](soft.txt)

There are two things one can learn as the allowed missing energy decreases. **Where events persist** can recover the tangents to the elastic collision surface. **How fast their rate falls** can determine a distance between two velocities. These two observations have different precision requirements.

The following argument does not require a single event with exactly zero radiated energy. It gives conditions under which both parts survive a change of observer and specifies failures to look for. The radiation formula, access to particular collisions and independent calibration of both instruments are substantive physical inputs.

## 1 · An exponent both instruments must share

On an endpoint of a hard scattering event, denote the hard preparation and outgoing labels collectively by $z$. A hard label can include the selected species, momenta and recoil setting. Let $N(U,D)$ be the expected event rate in a neighborhood $U$ of $z$ with total unresolved radiation cost $T\le D$. Use fixed reference units for rates and energies in logarithms. For a shrinking sequence of neighborhoods consider

$$
 B(z)=\lim_{U\downarrow z}\lim_{D\downarrow0}
 \frac{\log N(U,D)}{\log D}.
$$

Equivalently allow upper and lower limits in the inner limit if both outer limits agree. Require positive finite rates for arbitrarily small positive cuts on each chosen neighborhood. At fixed $U$ the hard rate can be tiny.

A sufficient condition is an integral over accepted hard labels $y\in U$ of $D^{B(y)}$ times a positive weight, with $B$ continuous. The remaining weight can depend on $D$ provided its total over each such $U$ has logarithm $o(|\log D|)$. Factoring out the smallest and largest powers in $U$ proves the claim by squeezing. This permits nonuniform hard cross sections. A wide fixed bin will generally favor its smallest exponent at tight cuts. An initially equal mixture of exponents 0.04 and 0.30 gives slopes 0.135769 and 0.040023 over two successively much lower ranges in [the replay](soft.txt).

**Comparison lemma.** Assume the observers identify the same events in corresponding neighborhoods of the same endpoint, with positive count weights comparable above and below. Their unresolved costs obey $cT\le T'\le CT$ there with $`0<c\le C<\infty`$. Then for positive constants $l,L$,

$$
 l N(U,D/C)\le N'(U',D)\le L N(U,D/c).
$$

The same inequalities work with inner and outer neighborhoods that tend to the corresponding point. Constants may depend on the chosen neighborhood, since $D$ goes to zero first. Take logarithms, divide by $\log D$ remembering its sign, and shrink the neighborhoods. **The exponents must agree.** This argument uses neither a linear law for transforming the hard four-momenta nor equal detector gains. It requires that the cuts compare the same disappearing radiation cost. For example, in calibrated units both instruments can have different positive bounded energy weights in every direction. A blind sector, a fixed background, a veto biased against low energies or missing information about a recoil source can invalidate the comparison. Using $T'=T^r$ with $r>0$ changes the exponent to $B/r$.

## 2 · From a measured exponent to a velocity transformation

In radiation-calibrated three-dimensional coordinates, let $\Pi_u=I-uu^T$ and take

```math
 J_u(v)=\frac{\Pi_u v}{1-u\cdot v},\qquad
 d\lambda=\kappa\left|\sum_i s_i J_u(v_i)\right|^2d\Omega\,\frac{d\omega}{\omega},
 \qquad 0<\omega\le\Lambda .
```

The $s_i$ are signed charges, outgoing positive for a unit positive charge and incoming negative for the same charge. Take $\sum_i s_i=0$ and $|v_i|<1$. This is the specified leading soft current for a real transition, with all moving charged legs combined before squaring. The sign convention has no effect on the squared current when reversed for every leg.

For the independent soft Poisson model of R199, the integral of the angular factor is exactly the exponent $B$ for the total photon energy cut. Its fixed-kinematics analogue in quantum electrodynamics is [Weinberg's inclusive rate, equations 19–22](https://arxiv.org/pdf/1903.11168#page=8), following [the original infrared analysis](https://journals.aps.org/pr/abstract/10.1103/PhysRev.140.B516). The usual relativistic soft theorem uses relativistic input. Here the use of this angular current for general charged velocities, in both calibrated descriptions, is an explicit additional hypothesis. R199 derived a related current for the field attached to a charge with recoil. A local record of that field does not supply an outgoing scattering rate.

Let $K=8\pi\kappa$, $f(x)=x\coth x-1$, $f(0)=0$, and

$$
 \cosh\chi(v,w)=\frac{1-v\cdot w}{\sqrt{(1-|v|^2)(1-|w|^2)}} .
$$

The squared angular distance between $J(v)$ and $J(w)$ integrates to $8\pi f(\chi)$. For a direct verification lift $v$ to $V=(1,v)/\sqrt{1-|v|^2}$, and use $[a,b]=a_0b_0-\mathbf a\cdot\mathbf b$ with $N=(1,u)$. The difference $V/[V,N]-W/[W,N]$ is orthogonal to $N$, so its negative squared norm is the squared transverse difference. Each diagonal term integrates to $4\pi$ in magnitude by polar integration. Combining the two denominators with a parameter gives the cross integral

$$
 \int\frac{d\Omega}{[V,N][W,N]}
 =4\pi\int_0^1\frac{dt}{1+2t(1-t)(\cosh\chi-1)}
 =4\pi\frac{\chi}{\sinh\chi}.
$$

Consequently the real soft exponent can be predicted from a *table of pair comparisons* by the identity for a zero-sum combination of vectors,

```math
 B=-K\sum_{i<j}s_i s_j f(\chi(v_i,v_j)).
```

This provides a cross-check against R199's field-overlap geometry if the relation of normalizations is known. Distinct soft final states can be correlated through their common charged legs. Adding independent single-particle exponents generally misses the cross terms.

### A one-charge comparison

Suppose one charged body scatters from a neutral target that contributes no leading soft current. The charge is unchanged, and its magnitude is absorbed in $K$. The soft exponent is $K f(\chi(v,w))$. Require that the label change for the charge depends only on its own velocity and is the same in incoming and outgoing uses. Let it be a homeomorphism $\Phi$ between open patches of the velocity ball. Suppose all sufficiently close pairs of velocities on the patch occur as endpoints with the comparison lemma applicable, or a dense subset sufficient by continuity.

The two calibrated response strengths $K,K'>0$ need not be assumed equal. Exponent agreement gives, locally,

$$
 \chi(\Phi v,\Phi w)=g(\chi(v,w)),\qquad
 g(x)= f^{-1}((K/K')f(x)).
$$

The function $f$ increases strictly for $x>0$ since $\sinh x\cosh x>x$. Put $r=\sqrt{K/K'}$. Since $f(x)=x^2/3-x^4/45+O(x^6)$, $g(x)/x\to r$. Divide a short hyperbolic geodesic of length $x$ into $n$ equal steps. The triangle inequality gives $g(x)\le n g(x/n)\to rx$. Apply the same argument to the inverse map on a short geodesic in its open image. Restrict to smaller neighborhoods if necessary so both paths are covered. It follows that $g(x)=rx$ for small $x$. Comparing fourth-order terms in $f(rx)=r^2 f(x)$ forces $r=1$.

**Thus the common endpoint rates fix both the scale and the local hyperbolic isometry**, conditional on the current and access hypotheses. No differentiability of the velocity relabeling was needed. Four independent lifted vectors from a small open patch fix its Lorentz map because their pairwise bilinear products are now fixed. Pairing any other lifted vector with this basis determines its image. Overlapping open patches force the same map on each connected region. This only determines a map of velocities. The separate question of which translations can realize the same collisions remains.

### Which nearby pairs can be probed?

There is a kinematic way to cover the needed pairs. Suppose a charged branch $E(p)$ and a neutral target branch $G(q)$ are twice continuously differentiable with positive definite Hessians on their patches. Suppose target velocities cover a neighborhood of $\nabla E(p)$. To compare $p$ with $p+t a$ for a unit direction $a$, choose $q_0$ with $a\cdot(\nabla E(p)-\nabla G(q_0))=0$ and distinct velocities. This is possible in dimension at least two. Set $q=q_0+\lambda a$ and solve

$$
 \frac{G(q)-G(q-ta)}{t}
 =\frac{E(p+ta)-E(p)}{t}.
$$

Both sides extend continuously differentiably through $t=0$ by integrating the derivatives along the segments. The derivative of the left side with respect to $\lambda$ at zero is $a^T G''(q_0)a>0$. The implicit function theorem gives a nearby target for small $t$. The argument works in a neighborhood of the direction and initial momentum as well, with finitely many charts for the direction sphere. Local invertibility of the charged velocity map then covers all sufficiently close pairs. This only places endpoints on the allowed energy and momentum surface. It does not establish that the interaction can produce the events, that an actual neutral target covers these velocities, or that an observer can measure them.

## 3 · A finite recoil and resolution bound for collision tangents

The following estimate is independent of the angular current. Take incoming momenta $p,q$ on branches $E,G$ and let $w=|\nabla E(p)-\nabla G(q)|>0$. Write $n=(\nabla E(p)-\nabla G(q))/w$ and take a unit $a\perp n$. Assume both Hessian norms are bounded by $H$, and both speeds by $V$, on the small neighborhoods used. Work in common calibrated units. Suppose the unresolved waves carry energy $S\le D$ and total momentum $k$ with $|k|\le S$. The latter follows from addition of radiation momenta with energy equal to their norms.

Take proposed outgoing momenta

$$
 p'=p+t a+z n,\qquad q'=q-t a-z n-k .
$$

Energy conservation requires $E(p')+G(q')+S=E(p)+G(q)$. At $z=0$ the absolute residual is at most $Ht^2+(1+V)D$ by Taylor's theorem and cancellation of the linear term. Put

$$
 Z=\frac{2[Ht^2+(1+V)D]}{w}.
$$

If $H(2t+2Z+D)\le w/2$, the derivative of the residual with respect to $z$ is at least $w/2$ throughout $[-Z,Z]$. A root exists there by the intermediate value theorem. Thus **every allowed soft total admits a compensating recoil of order $t^2+D$** for this fixed pair. The estimate degenerates when the velocities coincide. Taking $w$ to zero jointly with $t$ requires separate control.

Now let $F_1,F_2$ be any one component of what the second observer assigns to the two hard legs, written as functions of their first-observer momenta. This could be a momentum or an energy. Suppose the gradients have norms at most $L$ and the Hessian norms are at most $M$. Require that an actual event used in the comparison is represented to momentum tolerance $h$ on each of the four legs around an allowed configuration above. Include any uncertainty of the incoming packets or bin placement in $h$. Require the second observer's absolute hard sum discrepancy to be at most $\Delta$ on that event, including the omitted radiation, unreturned instruments and readout uncertainty. A bounded cost comparison and calibrated residuals might give $\Delta\le C D+4e$ for scalar reading error $e$, but that transfer must be checked.

Comparing with the tangent points $p+ta,q-ta$ and Taylor expanding gives

$$
 |(\nabla F_1(p)-\nabla F_2(q))\cdot a|
 \le Mt+\frac{L(2Z+D+4h)+\Delta}{t}.
$$

Consequently any sequence of shared events with $D,h,\Delta=o(t)$ as $t\downarrow0$ forces exact tangent agreement. If the events cover a spanning set of tangent directions, the gradient difference is parallel to the velocity difference. Continuity then suffices for a dense set of incoming pairs. The same conclusion holds with differentiable $F_i$ locally Lipschitz near the two points, replacing $Mt$ by a remainder tending to zero. No probability distribution, exact zero-photon event or choice of linear observer transformation is required for this implication.

This result retains the hard premise. The same species, the same transfer and the same endpoint must be identifiable in both descriptions. Hidden work of order $t$ could disguise a nonzero derivative. For instance with $E=G=|p|^2/2$, $p=-q=(0.45,0,0)$ and $a=(0,1,0)$, the assignment $F_1=F_2=p_xp_y$ has tangent discrepancy 0.90. A device that supplies or discards this amount times $t$ to leading order can mask its failure. [The script](soft.py) checks the root construction and the resulting discrepancy on 400 arbitrary radiation totals. This calculation checks kinematics and a false assignment, without supplying a scattering amplitude.

## 4 · Which limiting events can a finite experiment obtain?

**Minimal support requirement.** For each needed fixed nonzero small transfer and every sufficiently narrow packet neighborhood, suppose there are events of positive probability with arbitrarily small missing energy. Take $t_j\downarrow0$. First choose a packet width at most $t_j^2$ in scaled units. Then choose $D_j\le t_j^2$ as small as necessary at this fixed setting. If the instruments agree on these events with $\Delta_j=o(t_j)$, section 3 applies. This diagonal choice does not require a uniform soft theorem as scattering becomes forward. A collision probability tending to zero is compatible with support. An exact selection rule forbidding those events is not. If every event must radiate at least $c t$ for fixed $c>0$, the required supports are empty for small $t$.

**Conditional rates.** For the specified Poisson process, the sum $S$ of soft energies has finite mean $B\Lambda$. For $`0<D\le\Lambda`$,

$$
 \Pr(S\le D)=\frac{e^{-\gamma B}}{\Gamma(1+B)}
 \left(\frac{D}{\Lambda}\right)^B.
$$

Excluding every point above $D$ gives the power, and scale invariance gives the same conditional factor for the remaining sum. The Laplace transform of $S/\Lambda$ is $\exp[B\int_0^1(e^{-sx}-1)dx/x]$, asymptotic to $e^{-\gamma B}s^{-B}$ with Euler's constant $\gamma$. Integrating the power density below one gives the stated factor. This is R199's total-energy calculation. Fixed $B>0$ makes the probability vanish at zero cut. At $B=0$ the leading soft process is empty, and any subleading radiation must be treated separately.

For a small transfer with each charged leg retaining its charge, the exponent itself can collapse. On the closed velocity ball of radius $V<1$, the derivative of $J_u$ has norm at most $(1-V)^{-2}$. Thus

```math
 B_t\le \frac{4\pi\kappa}{(1-V)^4}
 \left(\sum_{\text{charged legs } i}|Q_i|\,|v_i'-v_i|\right)^2
 =O(t^2)
```

for smooth velocities changing by $O(t)$. This includes every charged participant, also the apparatus if it moves. For the ideal conditional model with $`0<D_t\le\Lambda_t`$ and $B_t\to0$, acceptance tends to $e^{-b}$ if $B_t\log(\Lambda_t/D_t)\to b$, including zero acceptance for $b=\infty$. For instance any polynomially small cut relative to $\Lambda_t$ gives acceptance approaching one under this bound. Relative cut $\exp(-1/B_t)$ gives $e^{-1}$. If the independent process fails, even a first-moment estimate $\mathbb E S_t\le Ct^2$ conditional on the prepared hard bin would imply $\Pr(S_t>t^{3/2})\le C\sqrt t$ by Markov's inequality. The mean estimate is additional information about all unresolved energy.

The fixed-angle formula alone does not justify high acceptance along a joint limit. [Weinberg, end of section III and section IV](https://arxiv.org/pdf/1903.11168#page=10) exhibits the tightening of the soft validity range toward forward Coulomb scattering. A hard weight or the useful scale $\Lambda_t$ may itself collapse. [Schönherr and Krauss, sections 3 and 4](https://arxiv.org/pdf/0810.5071#page=11) also treat explicit recoil in constructing radiative events. Acceptance within an assumed soft sample is different from the fraction of all launches creating that sample.

**A rate budget.** Let $p_t$ be the probability per independent launch of preparing the relevant hard bin and passing the stipulated selections *before* the final cost cut. Let $A_t$ be the conditional acceptance. The probability of at least one event in $N$ attempts is $1-(1-p_t A_t)^N$. Observing a tangent and measuring an exponent can have very different costs. Conditional on passing $D$, the fraction that fails a tenfold tighter cut is $r=1-10^{-B}$ in the ideal model. Estimating this fraction to 10% relative root mean square error takes at least $100(1-r)/r$ independent accepted events using the sample proportion. For small $B$ this scales as $1/B$. The leading angular measurement can become difficult precisely where the tangent limit becomes clean.

Take the preceding center-of-momentum example with one charged and one neutral body, $K=2/(137\pi)$ for illustration, $\Lambda=0.1$, $D=t^2$ and a deliberately chosen hard-bin probability $p_t=t^4$. This represents two shrinking transverse widths of order $t^2$ with a regular density of order one. It is not a fitted cross section. Use the exact unperturbed elastic direction for the soft rate. All entries below are synthetic.

| Transfer | Conditional soft acceptance | Launches for 95% chance of one event | Accepted events for 10% precision on rejection fraction |
|---:|---:|---:|---:|
| 0.10 | 0.9999548 | 29,958 | 2,212,225 |
| 0.025 | 0.9999938 | 7,669,121 | 35,752,933 |
| 0.00625 | 0.9999994 | 1,963,284,271 | 572,399,012 |

There is no fixed resource bound for the continuum inference. The weak support argument and the stronger inference of the exponent should be reported separately.

## 5 · A measurement that could challenge the assumptions

For several independent settings, record the projectile and recoil using calibrations made outside the tested energy law. Vary the inclusive missing-energy cut inside each hard bin, estimate the log slope, then repeat after narrowing the bins. Check slopes under a different bounded directional response. Test the signed-current formula on a held-out set of transitions. The neutral-target reduction requires a verified absence of other leading currents. A hard momentum reconstructed by imposing the candidate elastic curve cannot then independently confirm that curve.

For an example of the selection problem, [the MUonE test beam study, table 1 and section 4](https://arxiv.org/pdf/2102.11111#page=10) reported 3,235 candidates with an explicit angular-distance cut to the theoretical curve and 3,427 under an alternative vertex and acoplanarity selection. These samples overlap and carry different backgrounds. The study has two charged legs and a material target. Its counts do not measure the nested energy exponent or test the neutral-target reconstruction. They show why candidate selection and independent resolution checks belong in the question.

**Result.** The soft limit can, under separate rate and calibration hypotheses, provide a common record geometry and the collision tangents needed to test a material dynamics. It does not prove that an actual observer realizes every required comparison. Deriving the asymptotic rates of interacting prepared packets, with their detector response and recoil, from the same underlying dynamics remains open.

