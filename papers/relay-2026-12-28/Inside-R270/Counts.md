# Two ticks determine the position records

**Daniel John Murray · The Bounded Observer · R267 · 27 December 2026 UTC**

*Dependency from the R268 edition. Source references outside this selection are named in plain text. See the [verification guide](Checks.md).*

[Guide](README.md) · Starting premises (R268, Basis.md) · [Clock from counts](Parity.md) · Calculation (R268, counts.py) · Results (R268, counts.txt)

## 1 · A finite inverse problem

Can an observer who only sees places and ticks predict every later position experiment? In the following model, three probabilities per kind of moving signal and a short set of pair comparisons suffice. Some pairs of dynamics agree in **every individual position experiment** and disagree at the second tick of the first joint experiment.

Use any finite number of distinguishable carriers on a line, or a sufficiently large cycle before wrapping. Each carrier has two internal directions per site. It takes the same translation-invariant unitary step at every tick. The only possible displacements are $+1,0,-1$. Both nonzero displacements occur. Basis (R268, Basis.md) gives a route to this architecture and marks its added assumptions.

Prepare specified point positions and the product of uniform mixtures on directions. The carriers move independently. At selected ticks one may apply real diagonal position projections, including arbitrary joint yes/no questions about the positions, record the outcomes and choose later projections or a stopping time from these records. First-meeting detection is a special case. Coherent interference between all surviving paths is retained. Directions are ignored. Additional writes depending on directions, interventions mixing sites, entangled direction preparations, recombination of distinct measured outcomes and paths winding around a ring need separate analysis.

**Calibration.** For each kind, launch from zero on independent trials. Measure

| Symbol | Event |
|---|---|
| $p$ | At the origin after one tick |
| $f$ | Two sites away after two uninterrupted ticks |
| $o$ | One site away after two uninterrupted ticks |

The two-tick trial has no intermediate position measurement. Both signs of displacement count. Write $q=1-p$. Compute

$$
c^2=f/q^2,\qquad s^2=1-c^2,\qquad
d^2=\frac{o}{4q}-\frac{p c^2}{2}.
$$

When $p>0$ set $x=o/(2pq)-1$ and $y^2=s^4-x^2$. Call a carrier active for the pair test when $p>0$ and $y^2>0$. These formulas apply to exact probabilities in the model. Inconsistent or ill-conditioned estimates should not be silently clipped to make them fit.

For an active pair $i,j$, launch them at $-1,+1$ with a same-site detector active at **both** ticks. Let $m_{ij}$ be the probability per launch that their **first** meeting is at zero on tick two. Set $u_i=p_iq_i/2$. The result will be

$$
m_{ij}=u_i u_j[3+2(x_i+x_j+x_i x_j-y_i y_j)] .
$$

Thus one pair test determines the product of the two unknown signs. With $k$ active species, use the edges of any spanning tree, a total of $\max(k-1,0)$ comparisons.

**Theorem.** The individual counts and these pair tests determine the probability of every finite measurement history specified above. If only individual and two-species experiments are allowed for calibration, the tested graph on active species must connect them to guarantee this general prediction. The bound is on the number of different pairs, with exact probabilities. It makes no claim that a single shot on each pair suffices.

## 2 · Put the step in a common notation

Suppress the carrier index. The free step has matrix symbol $V(k)=e^{ik}R+E+e^{-ik}D$. From the second harmonics of both unitarity identities, the nonzero right and left blocks have orthogonal initial spaces and orthogonal ranges. Each has rank one. Pick the outgoing basis and factor out the orthonormal input rows as a coin on the right. In these coordinates the two shift blocks before the coin are $rP_+$ and $lP_-$ with $r,l>0$. The first-harmonic unitarity equations force the remaining onsite block to have zero diagonal. Write its off-diagonal entries $b,d_0$. The constant terms of both identities give $r^2+|b|^2=r^2+|d_0|^2=l^2+|b|^2=1$. Hence $r=l=\sqrt q$ and the cross terms give $d_0=-\overline b$.

An overall phase, a shift of the momentum origin and a fixed diagonal basis change now put the coin in the real form below. Indeed the first two operations give arbitrary row phases on the coin while preserving the form of the onsite block up to its phase argument. A diagonal conjugation supplies the remaining relative column phase. Make the two first-row entries and lower-left entry nonnegative. Orthogonality fixes the remaining sign when both amplitudes are nonzero. If either vanishes choose the phases directly on the nonzero entries. We have obtained

```math
V(k)=\left[
\sqrt q\begin{pmatrix}e^{ik}&0\\0&e^{-ik}\end{pmatrix}
+i\sqrt p\begin{pmatrix}0&e^{i\chi}\\e^{-i\chi}&0\end{pmatrix}
\right]
C,\qquad C=\begin{pmatrix}c&s\\s&-c\end{pmatrix}.
```

Here $c,s\ge0,\ c^2+s^2=1$. Conversely every such expression is unitary. These transformations preserve the record probabilities. For a fixed endpoint every path gains the same phase from a momentum shift or overall phase, and the basis change is removed by the uniform preparation and the final trace. This use of a momentum shift can fail with winding.

## 3 · What the individual counts determine

For matrices of a single carrier use $\langle M,N\rangle=\mathrm{Tr}(M^\dagger N)/2$. The squared norm is its unpolarized probability when $M$ is an outcome amplitude. The onsite block has squared norm $p$. Repeating either extreme shift gives $q^2c^2/2$. For a net displacement of one, put $A_+=ER,\ B_+=RE$ and $A_-=ED,\ B_-=DE$. Each has squared norm $u=pq/2$. Multiplication gives

$$
\langle A_+,B_+\rangle=u s^2 e^{-2i\chi}=u(x-iy),
\qquad
\langle A_-,B_-\rangle=u s^2 e^{2i\chi}=u(x+iy).
$$

The two odd positions therefore have total probability $4u(1+x)$. This proves the calibration formulas, with $x=s^2\cos(2\chi)$ and $y=s^2\sin(2\chi)$. In particular

```math
d^2=p s^2\cos^2\chi=\frac{|\mathrm{Tr}\,E|^2}{4}.
```

A return **amplitude** invariant has been obtained from three position **probabilities**. The probability of staying alone is insufficient.

If $p=0$, the angle drops out. If $s=0$, the only off-diagonal phases are in $E$ and a diagonal conjugation removes them. Otherwise the individual counts determine $\chi$ up to $\chi\mapsto\chi+\pi$ and $\chi\mapsto-\chi$. Adding $\pi$ multiplies each stay by $-1$. At a specified endpoint, the number of stays modulo two is fixed by elapsed ticks minus displacement, so this factor cannot change any allowed history probability. Negating the angle is complex conjugation combined with the preceding sign change. With a single carrier, conjugating every amplitude cannot change any such probability. This proves individual indistinguishability, including intervening projections. For $y=0$ there is no choice left modulo the stay sign.

## 4 · The one comparison that remains

For the measurement in §1, use the plus blocks of the left carrier and the minus blocks of the right carrier. Of four possible products, $A_i\otimes A_j$ met already on tick one and was removed. The remaining amplitude is

$$
B_i\otimes A_j+A_i\otimes B_j+B_i\otimes B_j .
$$

The three squared terms give $3u_i u_j$. Two cross terms give $2u_i u_j(x_i+x_j)$. The remaining real cross term gives $2u_i u_j(x_i x_j-y_i y_j)$. This is the formula in §1. Removing the first coincidence matters. A free endpoint measurement on independent walkers would factor and could not expose the relative sign.

Fix the sign at one root and propagate along any connected test graph. The sign of every active $y$ is then determined up to simultaneous negation. In exact data all products must agree around every cycle. Simultaneous negation is conjugation of the entire apparatus, up to stay signs, and preserves every allowed record. The independent changes of frames, endpoint phases and parity signs commute with all position projections in the probability calculation. This proves sufficiency for any number of carriers. Agreement on all finite histories also gives agreement on the total first-hit probability by increasing deadlines.

Conversely, suppose the graph of tested pairs restricted to active species is disconnected, with at least two components. Conjugate one entire component only. Its individual and internal pair tests are unchanged. Inactive carriers can be made equivalent to their conjugates by independent basis or stay signs, so pairs with them cannot restore the missing comparison. The two-tick test across two active components changes by $4u_i u_j |y_i y_j|>0$ in absolute value. Even unlimited repetition within disconnected components cannot repair this. This lower bound assumes only one- and two-species calibration experiments. A measurement involving several species together is a different resource.

## 5 · Numbers and a test someone can repeat

Set $(c,p,\chi)=(0.6,0.30,\pi/4)$ for the first carrier. For the second use $(0.8,0.15,\pm\pi/6)$. All individual position histories of the second carrier agree in the two versions. Its triple is $(0.15,0.4624,0.3009)$. The first carrier's triple is $(0.30,0.1764,0.4200)$. Yet the middle arrival on the second tick has probabilities

| Second angle | First arrival at the middle, tick two |
|---|---:|
| Positive | 0.019819761963 |
| Negative | 0.025162238037 |

The calculation (R268, counts.py) generates forty four-species examples with random direction bases, momentum offsets and phases. It reconstructs each from the individual counts and a chain of three joint measurements. The replay (R268, counts.txt) compares all resolved outcomes in 480 further pair schedules and forty histories with time-dependent position masks. These are numerical controls, separate from the argument above.

## 6 · What can reject the model

Exact data require $0\le p<1$, $0\le f\le q^2$ and $|x|\le s^2$ for $p>0$. If $p=0$ then $o=0$. The synthetic replay checks for inadmissible inputs before bounding floating-point roundoff. The two values of a nondegenerate pair prediction are fixed by the three local counts on each side. A third pair can overdetermine a triangle. With nonzero $y_i$, normalize each inferred product to a sign. Their product around a loop must equal one. The formal calculation (R268, Record267.lean) checks the propagation of the products on an arbitrary connected graph.

These are tests of the specified coherent walk and apparatus. Unknown losses, imperfect directional mixtures, a changed detector, extra internal states or inhomogeneous steps can violate the premises. Near $p=0$ or $y=0$ the sign comparison can be very expensive. [The long-flight argument](Parity.md) finds a related clock observable for which this sign information is unnecessary.
