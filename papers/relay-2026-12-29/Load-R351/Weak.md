# A weak probe and the time it takes to learn

**Daniel John Murray · Bounded Observer · R351 companion · 29 December 2026 · Research draft**

[Illustrated PDF](Weak.pdf) · [Guide](README.md) · [Earlier construction](../Inside-R351/Read.pdf) · [Checks](Checks.md)

## 1. A comparison on the original system

Can an observer make an arbitrarily small change to a system and still resolve a difference that was invisible before the change? On a specified four-site network the answer is yes. There are two different prices in time.

Three bonds are marked. They form a star, a triangle or a path. Choose one mark for launch and detection. Increase the conductance of each of the other two from one to $1+\delta$. Do nothing during propagation. On each fresh trial, ask whether the signal returned at the same chosen time $t$.

**Score.** For a single choice of $\delta,t$, let $G$ be the smallest absolute difference in return probability between any two markings of different shapes. Distinguishing two placements of a path is unnecessary. A gap of 0.3 means thirty percentage points between the closest predictions that call for different answers.

**Two bounds.** A fixed useful gap can be obtained on the scale $1/\delta$. The best possible limiting gap is $7/16$. Reaching that limit requires a time of order at least $1/\delta^3$, and the sharp leading constant is $128\pi/3$. We give a schedule attaining it.

A small loading changes the generator only slightly. It can change the accumulated phase substantially. Long coherent evolution, known time units and repeated preparations are physical resources in this argument. The score measures discrimination in one probability, with no claim about optimal inference using several times.

## 2. Four responses from two loaded bonds

Write $b_e,b_f,b_g$ for incidence rows of the complete graph on four sites. The rows are oriented arbitrarily. Form $B_\delta$ by multiplying rows $f,g$ by $\sqrt{1+\delta}$. Evolve under the off-diagonal incidence Hamiltonian with upper block $B_\delta$ and lower block $B_\delta^\top$. From bond $e$ the real return amplitude is

```math
1-b_e\,C(B_\delta^\top B_\delta)\,b_e^\top,\qquad
C(x)=\frac{1-\cos(t\sqrt{x})}{x},\quad C(0)=t^2/2 .
```

This follows by expanding the exponential. On the site subspace perpendicular to constants, the squared frequency matrix is $4I+\delta(b_f^\top b_f+b_g^\top b_g)$. Put $\theta_k=t\sqrt{4+k\delta}$ and $C_k=C(4+k\delta)$.

If $f,g$ meet, orient them to have dot product one. Their sum and difference have squared lengths six and two, and shift factors three and one. Projecting $b_e$ onto these lines gives the coefficients of $C_3,C_1$ below. If they are disjoint, their plane has factor two. The residual perpendicular part always has factor zero.

```math
\begin{aligned}
S&=1-4C_0/3-2C_3/3 &&\text{star},\\
T&=1-2C_1 &&\text{triangle},\\
M&=1-C_0-C_2 &&\text{path, launch in middle},\\
E&=1-4C_0/3-C_3/6-C_1/2 &&\text{path, launch at end}.
\end{aligned}
```

All four amplitudes are between zero and one. Square them to obtain the probabilities. At $\delta=0$ they all reduce to $\cos^2 t$ before squaring. The measured baseline is identical for every marking, however long one waits.

## 3. A useful gap at inverse cost

At fixed time the distinction must disappear as the loading vanishes. The norm of the change to the Hamiltonian is at most $\sqrt3(\sqrt{1+\delta}-1)$, from the two-row Gram matrix. Integrating the difference of the unitary evolutions bounds the change of each amplitude by $t$ times that norm. For probabilities the factor is at most twice as large. Comparing with the common baseline gives

```math
G\le 4\sqrt3\,t(\sqrt{1+\delta}-1)\le2\sqrt3\,t\delta .
```

Hence maintaining any fixed positive gap requires at least inverse time. For a matching order take $t=n\pi$ and $\delta=8/(3n)$. The zeroth component vanishes and the phases modulo $2\pi$ approach $2k\pi/3$. Consequently

$$
(S^2,T^2,M^2,E^2)\longrightarrow
(1,\ 1/16,\ 25/64,\ 169/256),\qquad G\longrightarrow 21/64 .
$$

A finite certificate follows from rationalizing the square root and using the Lipschitz bound on cosine. For $0\le k\le3$,

$$
\left|C_k-\frac{1-\cos(2t+tk\delta/4)}4\right|
\le\frac{k\delta}{8}+\frac{t(k\delta)^2}{256}
\le\frac{1+\pi/4}{n}.
$$

When $n\ge229$ the right side is below $1/128$. The elementary separation lemma in the Lean file gives $G\ge1/4$. For an arbitrary small positive loading, choosing $n$ nearest to $8/(3\delta)$ has the same limiting phases and gap.

A weak change in rate has time to accumulate. For related limits on Hamiltonian estimation see [Aharonov, Massar and Popescu](https://arxiv.org/abs/quant-ph/0110004). The cubic cost below concerns the specified probability score.

## 4. A ceiling that no finite wait attains

For positive loading let $d=1/(4+\delta)$. Since $|S-E|=|C_1-C_3|/2\le d$, and both amplitudes lie in $[0,1]$, their squared difference is largest when the larger is one and the smaller is $1-d$. It follows that

$$
G\le |S^2-E^2|\le 2d-d^2=g(\delta)=\frac{7+2\delta}{(4+\delta)^2}.
$$

**Strictness.** Equality would require $C_1=2d$ and $C_3=C_0=0$, since $C_3<2d$. Thus $\theta_0,\theta_3$ would be even multiples of $\pi$ while $\theta_1$ was an odd multiple. But $\theta_3^2=3\theta_1^2-2\theta_0^2$. Dividing by $\pi^2$ and reducing modulo four gives the contradiction $0=3$.

**Sharpness for generic loading.** Aim for phases $0,\pi,\theta_2,0$ with $\cos\theta_2=-\delta/(4+\delta)$. Then $S=1$, $T=1-4d$ and $M=E=1-d$. The smaller separation of the squared values is exactly $g(\delta)$ since $4d-14d^2>0$.

For rationally independent frequencies every neighbourhood of the target occurs. Indeed every nonconstant Fourier character has zero time mean by integrating its nonzero frequency. Uniform trigonometric approximation extends this to equality of time and space means for continuous functions on the torus. Apply it to a positive bump inside the neighbourhood.

Each nonzero integer relation defines a nontrivial analytic function of $\delta$. Its first four Taylor coefficients at zero cannot all vanish by the Vandermonde matrix on $0,1,2,3$. Its zeros are isolated. The union over integer relations is countable. Thus outside a countable exceptional set the least upper bound is $g(\delta)$, even though no finite time attains it.

## 5. Why maximum contrast takes cubic time

Consider any sequence $\delta\downarrow0$, $t\ge0$ with $G\to7/16$. Pass to any convergent subsequence of the four phases modulo $2\pi$. Equality in the limiting bound forces $S=1,E=3/4$. The other order would require $E=1$, which forces $C_0=C_1=C_3=0$ and also $S=1$.

At the limit we must therefore have $C_0=C_3=0,C_1=1/2$ and $T=0$. The middle path must stay separated from both extremes, so

$$
7/16\le M^2\le9/16,\qquad
M=(3+\cos\theta_2)/4,\qquad
\sqrt7-3\le\cos\theta_2\le0 .
$$

Up to sign the middle angle is between $\pi/2$ and $2\pi/3$ modulo $2\pi$. The third difference

$$
D=\theta_3-3\theta_2+3\theta_1-\theta_0
$$

must therefore be at least $\pi/2$ away from an integer multiple of $2\pi$ in the limit. Indeed it reduces to $3\pi-3\theta_2$ modulo $2\pi$. Compactness gives this lower limit for the distance along the original sequence.

Now use the unwrapped phases. For $f(x)=\sqrt{4+x}$ the third derivative is $3/(8(4+x)^{5/2})$. Applying the fundamental theorem of calculus three times gives

```math
0\le D=t\int_{[0,\delta]^3}f'''(x+y+z)\,dx\,dy\,dz
\le\frac{6}{512}t\delta^3.
```

Thus $\liminf t\delta^3\ge128\pi/3$. This argument allows arbitrary real read times. It imposes no sampling grid.

## 6. A schedule that reaches the time bound

Take $t=\pi N$. For integer $N$ of order $\delta^{-3}$ the phases obey, uniformly on the four indices,

$$
\frac{\theta_k}{\pi}=2N+ak+bk^2+ck^3+O(\delta),\quad
a=\frac{N\delta}{4},\quad b=-\frac{N\delta^2}{64},\quad
c=\frac{N\delta^3}{512}.
$$

The remainder follows from the bounded fourth derivative near zero. Set $c_\ast=1/12$. Start at $N_0=512c_\ast/\delta^3$. Move to the nearest real $N$ for which $b=-1/2$ modulo two. Move again to the nearest real $N$ making $a=17/12$ modulo two. Finally round to the nearest integer.

These three moves cost at most $64/\delta^2$, $4/\delta$ and $1/2$. Hence $c=c_\ast+O(\delta)$, and both targeted congruences hold to $O(\delta)$. Substitution gives limiting phases in units of $\pi$ equal to $0,1,3/2,0$ modulo two. Therefore

$$
(S^2,T^2,M^2,E^2)\to(1,0,9/16,9/16),\quad
G\to7/16,\quad t\delta^3\to128\pi/3 .
$$

**A refinement.** Instead set $c_\ast=1/12+\sqrt\delta$ and target $b=-1/6-4c_\ast$ and $a=7/6+3c_\ast$. The middle phase in units of $\pi$ shifts from $3/2$ to $3/2-2\sqrt\delta+O(\delta)$. The others remain within $O(\delta)$ of cosine extrema. This lowers $M$ below $E$ by order $\sqrt\delta$, keeping its two required separations larger than the limiting constraint from $S,E$. Consequently $0\le g(\delta)-G=O(\delta^2)$ at the same leading time cost.

## 7. How fragile is the advantage?

The schedules specify a time in units of a common coupling. An internal observer still needs a way to set the load and to wait for the specified interval. The bounds measure one coherent evolution per trial. They give no free sample of a probability.

**Calibration.** Let the implemented Hamiltonian differ from the target in operator norm by at most $\eta$ and the read time be off by at most $h$. Comparing the evolutions first at the actual time and then shifting the ideal time, the probability error is bounded by

$$
2\big((t+h)\eta+h\sqrt{4+3\delta}\big).
$$

An operator mismatch $o(\delta)$ is sufficient for vanishing error on the shorter schedule when $h=o(1)$. The cubic schedule has the more demanding sufficient condition $o(\delta^3)$. Some structured perturbations cost less. A necessary precision for all possible errors does not follow from this estimate.

**Loss.** Consider a particular competing model. Each trial survives independently with probability $\exp(-\gamma t)$, the same for all four cases. Record losses as misses. The new gap is bounded by

```math
e^{-\gamma t}G\le 2\sqrt3\,\delta\,t e^{-\gamma t}
\le \frac{2\sqrt3\,\delta}{e\gamma}\quad(\gamma>0).
```

At fixed loss rate no useful per-launch gap survives arbitrarily weak loading. Keeping only flagged survivors instead consumes $e^{\gamma t}$ launches in expectation per survivor. A loss model is an added physical premise.

A large limiting separation therefore carries little practical weight without an accompanying coherence and calibration budget. The shorter schedule can be preferable even in an ideal numerical simulation.

## 8. What this comparison resolves

R351 put a switching schedule into an engineered network. Here the only change to the four-site specimen is the same fixed increase at two marked bonds. The readout is one return probability on the third bond. The price is repetition and a calibrated waiting time. No copy of the unknown arrangement is placed in a clock layer.

**A finite example.** Take $n=256$, $\delta=1/96$, $t=256\pi$. Direct evaluation predicts probabilities approximately $0.99998$ for a star, $0.06377$ for a triangle and $0.39159$ or $0.66118$ for a path. Only the class matters. The certified gap is at least $1/4$.

With exact calibration and independent Bernoulli trials, classify the empirical frequency by the closest of the four predictions. A wrong shape requires a deviation of at least $1/8$. The two-sided [Hoeffding bound](https://doi.org/10.1080/01621459.1963.10500830) gives at most $2\exp(-m/32)$ for $m$ trials, below one percent at $m=170$. The count assumes no systematic error. The stability appendix gives an exact collision. A surplus of $1/96$ on one unmarked bond makes a star and a triangle indistinguishable at every wait for this load. Three different load settings recover the class under that specific error model.

**Relation to the larger goal.** The same operator that describes the specimen governs the loaded experiment. For any fixed duration, the evidence disappears as the intervention vanishes. For an appropriately lengthening duration, the same vanishing intervention resolves the hidden shape. The order of limits makes a measurable difference.

The proof presumes coherent incidence dynamics and the power to mark, load, prepare and read. It does not derive those powers, the four sites, a spacetime geometry or a human experience. The result is a precise constraint on an observer inside a model. The physical validity of the model remains an experimental question.
