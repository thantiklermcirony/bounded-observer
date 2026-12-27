# What a first record reveals about motion

**R263 · An inverse problem, a symmetry and a prospective test**

[Guide](README.md) · [First-contact theorem](Meet.md) · [Narrow packets](packets.txt) · [Reversed launches](reverse.txt) · [Lean](Record.lean)

## 1 · What the detector misses

The [theorem](Meet.md) gives a weight $K$ for an approaching velocity pair. Faster closing alone does not determine that weight. For example, the pairs $(1/2,0)$ and $(1/4,-1/4)$ close by the same half link per tick. Their limiting probabilities are $2/3$ and $16/25$. A third pair $(1/5,-1/3)$ closes faster than either of them, but gives exactly the first probability.

Two preparations at opposite launch sites allow a stronger check without selecting velocities. Keep the species labels, internal state and motion laws fixed. In experiment A put species 1 on the left. In experiment B put species 2 on the left. Couple the incoming pair to fresh storage in each experiment, exchanging the species roles in the detector as well. The same detector could supply separate channels for both orientations. Count all launches, including runs that leave no tag.

For a record at $(t,m)$, reconstruct the two ray slopes as

$$
u_\mathrm{left}=\frac{m+L}{t},\qquad v_\mathrm{right}=\frac{m-L}{t}.
$$

In B swap their order when tabulating by species. The resulting pair will be denoted $(\hat u,\hat v)$. Give the record weight

$$
A_L(t,m)=\frac{(t+L)^2-m^2}{4Lt}.
$$

Give an empty run zero weight. This formula uses only the initial separation and the tag. It is independent of both coin settings and of the initial polarization.

**Two-order recovery theorem.** Use point launches, arbitrary joint coin state and a common scaled deadline $D\ge1$ with $T=\lfloor DL\rfloor$. For any bounded continuous function $f$ on the square of speeds, sum the two per-launch averages in expectation. Then

```math
\lim_{L\to\infty}\sum_{j=A,B}
\mathbb E_j[\mathbf{1}_{t\le T}A_L(t,m)f(\hat u,\hat v)]
=\int_{|u-v|\ge 2/D} f(u,v)\,d\nu_\xi(u,v).
```

This recovers the free joint velocity distribution outside the unresolved strip. It applies to entangled inputs. A product of two independently measured single-particle histograms generally gives the wrong reference in that case. Measure the joint free distribution with the detector absent.

**Proof.** The first-contact map inverts to the two slopes above. For $u>v$, substitution gives

$$
K(u,v)=\frac{4\tau}{(\tau+1)^2-X^2}=\frac{1}{A_L(t,m)}
$$

on the limiting rays. In this equation $A_L$ means its scale-free expression in $\tau=t/L,X=m/L$. The deadline retains $u-v\ge2/D$. On the second launch order the same calculation retains $v-u\ge2/D$. They cover disjoint half regions and exchange both factors in the joint law. The boundary has zero probability by absolute continuity. The weights are bounded for fixed $D$, so weak convergence applies. Explicitly the fastest paths give $|m|\le t-L$ and

$$
1\le A_L(t,m)\le\frac{(D+1)^2}{4D}=:B_D.
$$

The lower bound uses the extreme site. The upper bound occurs geometrically at $m=0$ and $\tau=D$, since $(\tau+1)^2/(4\tau)$ increases for $\tau\ge1$. The spectral support may be smaller. This completes the proof.

Taking $D$ large **after** the separation limit recovers the full free law, since the diagonal has measure zero. The price grows as $B_D\sim D/4$. At a fixed deadline there is no information from this limiting measurement about changes to the free law supported entirely inside the strip, unless additional restrictions on allowed inputs link the two regions. The theorem does not invert individual microscopic histories or measure a pre-existing velocity of each particle.

### A numerical check with entanglement

Use $a=0.6,b=0.8$ and state $(2,i,-1,1-i)/\sqrt8$. For $D=6$, the missing strip is $|u-v|<1/3$ and the cap is $49/24$. [Direct evolution](reverse.py) removes both excitations at first contact. An independent angular quadrature computes the free measure, with no collision weight. Entries are unnormalized moments, summed over the two experiments.

| Half separation | Raw hit sum | Corrected mass | First species | Second species | Product |
|---:|---:|---:|---:|---:|---:|
| 4 | 0.5131380 | 0.6109163 | −0.1285372 | 0.0794486 | −0.0712756 |
| 16 | 0.4846126 | 0.5854707 | −0.1020934 | 0.0865828 | −0.0599331 |
| 48 | 0.4799030 | 0.5810476 | −0.0971101 | 0.0882939 | −0.0579341 |
| Free target | — | 0.5788537 | −0.0946871 | 0.0891780 | −0.0570074 |

The largest discrepancy among the four corrected entries fell from 0.03385 to 0.00242. This is a finite numerical comparison. The [complete table](reverse.txt) includes the intermediate separations. No finite-distance convergence rate is inferred.

## 2 · What transformations leave the measurement unchanged?

Put $r(u)=(1+u)/(1-u)$. On the approaching branch,

```math
1-K(u,v)=r(v)/r(u),\qquad
-\tfrac12\log(1-K(u,v))=\mathrm{atanh}\,u-\mathrm{atanh}\,v.
```

The log coordinate is unique up to an additive origin once the factor $1/2$ is chosen. Set either speed to a reference speed to see this. The factor fixes unit slope at zero. For ordered $u>v>w$ the three miss probabilities obey

$$
1-K(u,w)=(1-K(u,v))(1-K(v,w)).
$$

This concerns three separate experiments with well-resolved speed pairs. Averaging over broad velocity distributions before multiplication need not preserve it. There is no assertion of independence for repeated encounters.

**Classification.** Consider a common change of speed labels $f$ that preserves this oriented kernel on every pair in a speed interval. Positivity for approaching pairs forces strict order preservation. The ratio above gives $r(f(u))/r(u)=r(f(v))/r(v)$, so the positive multiplier is constant. Solving yields precisely

$$
f(u)=\frac{u-\beta}{1-\beta u},\qquad |\beta|<1.
$$

Conversely each such change preserves the kernel where defined. A comparison against one reference speed in both orders suffices. When zero is available, $\beta=-f(0)$. These are the one-dimensional velocity boosts. The measurement determines relative rapidity without assuming a spacetime boost group.

**The obstruction.** For a fixed coin $a<1$ the accessible group speeds fill the band $[-a,a]$. A positive $\beta$ sends the left endpoint below $-a$. A negative one sends the right endpoint above $a$. Even an injective relabelling of this whole closed band into itself leaves only the identity. A band endpoint is a limiting velocity even when it has zero point probability. Thus exact symmetry of the conditional weight coexists with a preferred lattice frame, a nonrelativistic dispersion in general and unequal species bands. This model is an explicit counterexample to inferring full invariance of the dynamics from the rapidity identity.

For small speeds, $`\mathrm{atanh}\,u=u+u^3/3+\cdots`$. Ordinary subtraction approximates the rapidity difference locally. Euclidean measurement of the site separations is built into the line model and is valid for that purpose. The failed step is extrapolating equal differences of slopes to equal probabilities of recording.

## 3 · Two possible experiments

**Broad preparations.** Compare the two-order reconstruction with the joint free distribution, first with the four functions $1,u,v,uv$ and then with a held-out bounded function chosen in advance. Fix $L,D$, preparation, launch counts, tag coupling, readout losses and time calibration before looking at the data. Use the finite propagator for predictions at the actual settings. A finite free flight also has its own error. The asymptotic target alone supplies no certified tolerance for a finite device.

If $0\le f\le1$ and each order is repeated independently $n$ times with ideal readout, the two sample means summed differ from their finite-model expectation by more than $\epsilon$ with probability at most $2\exp(-n\epsilon^2/B_D^2)$ by Hoeffding's inequality applied to $2n$ trials. This bound concerns sampling only. It grows weaker at longer deadlines. A separately sampled reference, correlated noise, losses and multiple comparisons need their own accounting.

**Narrow preparations.** With a common readout efficiency $e>0$ acting only after collection, observed probabilities $q_{uv}=eK(u,v)$ for ordered speed pairs obey

$$
e=\frac{q_{uv}q_{vw}}{q_{uv}+q_{vw}-q_{uw}}.
$$

Use one triple for calibration and a disjoint triple for prediction. A nonpositive denominator or an inferred value above one is incompatible with the exact, noiseless model. Small denominators amplify noise. A detector that changes the scattering itself cannot be calibrated this way.

[Direct Gaussian packet simulations](packets.py) with both coins 0.8, launch offsets even, $L=48$, and $T=336$ give the following. These are point estimates for finite packets. Their support and width grow with $L$ in this illustration. The theorem uses a different, iterated limit.

| Left speed | Right speed | Finite detector | Narrow-band limit |
|---:|---:|---:|---:|
| 1/2 | 0 | 0.654870 | 2/3 |
| 1/4 | −1/4 | 0.622947 | 16/25 |
| 1/5 | −1/3 | 0.654698 | 2/3 |
| 0 | 1/2 | 0.000720 | 0 |

[Smaller launches](packets.txt) show substantial finite-size effects. The reversed, receding example is a control. The numerical regression threshold on the last column was chosen after checking the outputs.

## 4 · What would count as a failure?

With a calibrated realization, disagreement with the complete finite predictions would challenge this model of the preparation, evolution and detector together. Vary the storage depth and ring size to check for returns first. The exact discrete rule predicts zero vertex hits at odd separation. A crossing-sensitive detector changes that prediction.

Even perfect agreement with the limiting law would allow a classical simulation that draws correlated free velocities, computes their intersection and randomly keeps a fraction $K$. The macroscopic statistic alone cannot select quantum mechanics. Phase-sensitive interference tests, such as the earlier four-arrival test in R262, impose extra constraints. Nor does the calculation establish that every finite observer must have this interaction. It isolates a condition under which a familiar hyperbolic coordinate can be reconstructed directly from event counts.
