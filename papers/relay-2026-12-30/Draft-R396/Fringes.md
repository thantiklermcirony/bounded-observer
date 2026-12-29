# The question in the middle

**Daniel John Murray · Bounded Observer R396 · Main timing result · 29 December 2026**

[Guide](README.md) · [Unknown initial states](Delays.md) · [One waiting time](Controls.md) · [Direct simulations](fringes.py) · [Results](fringes.txt) · [Algebra in Lean](Fringes.lean) · [Random times](RandomTimes.md)

Two separate devices can reproduce **the entire timing curve** expected of two controls on one quantum bit. The distinction is what happens if we ask another question while the first answer is changing. This note gives a finite list of exact correlations that certifies the algebra of the parts of the controls responsible for changing the answers. It assumes neither an upper bound on their strength nor a physical principle of minimum cost.

The price is precise timing, a common maximally mixed preparation, specified measurement dynamics and reliable addition of static generators. The proof is conditional on a finite complex quantum realization. The initial and final readings live on one device. No decomposition into sites, dimension, reference axes, interaction range or drift spectrum is prescribed.

## 1. Data and conclusion

Take the controls $A_a$, drift $D$ and binary Lüders questions of [Controls](Controls.md). Identity components may be left in the generators. Each launch starts at $I/d$. Ask each question twice with no time between, requiring certainty of agreement. As proved there, the effects are projections. Write $Q_a$ for the associated Hermitian signs.

Let $f_a(H,t)$ be the expected product of the two recorded signs of question $a$ separated by time $t$ at generator $H$. With $Q(t)=e^{itH}Q_ae^{-itH}$,
$$
 f_a(H,t)=\tau(Q_a Q(t)),\qquad \tau=\mathrm{Tr}/d .
$$
The formula follows by summing the two outcomes of the first read with signs. Its weighted state is $Q_a/d$. Set $`t_1=\pi/8,\ t_2=\sqrt3\,\pi/8`$. Require the entries below at times $t=k t_j$ for $k=1,2,3,4$, $j=1,2$. Use both orders of each pair. The graph specifies which pairs are called linked.

| Generator | Question | Mean product |
|---|---|---|
| $D$ | Every $a$ | $1$ |
| $D\pm A_a$ | $a$ | $\cos(2t)$ |
| $D\pm A_a$ | Every $b\ne a$ | $1$ |
| $D+A_a+A_b$, separate | $a$ | $\cos(2t)$ |
| $D+A_a+A_b$, linked | $a$ | $`(1+\cos(2\sqrt2\,t))/2`$ |

One more type of trial is essential. Ask $a$, evolve for time $t$, ask $b$ and ignore its sign, evolve for another $t$ under the same $H$, and ask $a$ again. The mean product of the first and last signs is
$$
 g_{ab}(H,t)=\tau\big(Q(-t)\mathcal D_b(Q(t))\big),\qquad
 \mathcal D_b(L)=(L+Q_b L Q_b)/2.
$$
Here $\mathcal D_b$ is the orthogonal projection onto the operators commuting with $Q_b$. This formula assumes an ideal intermediate read of negligible duration, with no feedback. Require

* for every distinct pair, $\delta_{ab}=g_{ab}(H,0)$ is either zero or one,
* for every ordered **linked** pair, at $H=D+A_a+A_b$ and $`t_*=\pi/(2\sqrt2)`$, $`g_{ab}(H,t_*)=1-\delta_{ab}`$.

A value zero is zero **correlation**, meaning agreement half the time. A value one is certain agreement.

**Theorem.** These data hold if and only if the questions are pairwise commuting or anticommuting signs and the unique decomposition
$$
 B_a=(A_a-Q_a A_a Q_a)/2,\qquad C_a=A_a-B_a
$$
has the following properties.

1. Each $B_a$ is a Hermitian involution. It anticommutes with $Q_a$ and commutes with every other question.
2. $B_a B_b=-B_b B_a$ on links and $B_a B_b=B_b B_a$ off links.
3. Each of $D,C_1,\ldots,C_m$ commutes with **every** $Q_b$ and **every** $B_b$. Their commutators with one another are unrestricted.

Consequently section 3 of [Controls](Controls.md) applies to the visible generators $B_a$. For a matching of $n$ links on $2n$ labels, the device contains $n$ qubits with an undetermined multiplicity. The full $A_a$ need not be involutions. The invisible terms may interact among themselves, but they cannot change any history built from the specified questions and any sequence of static settings in this model. Indeed the propagators factor at each step and the invisible factors commute past every visible factor and every projector before cancelling in probabilities.

## 2. Why two time intervals suffice for exact data

In an eigenbasis of $H$, $f(t)$ is an average of $\cos(xt)$ with nonnegative weights $`|(Q_a)_{ij}|^2/d`$ summing to one, where $x=|h_i-h_j|$. For each interval $t_j$, the four measured harmonics and the normalization give every polynomial moment through degree four in $z=\cos(xt_j)$, by the multiple-angle identities. If the target frequency is $\omega=2$, use the nonnegative polynomial $(z-\cos(\omega t_j))^2$. For a linked pair use $\omega=2\sqrt2$ and
$$
 (1-z)^2(z-\cos(\omega t_j))^2 .
$$
Each has zero average under its target. Hence every supported frequency obeys the corresponding root constraint at **both** intervals. A constant target uses $1-z$.

For a nonconstant target the only possibilities are $x=u+16k=v+16l/\sqrt3$, with integers $k,l$ and $`u,v\in\{\pm\omega\}`$, also allowing zero for the linked case. Since $u-v$ lies in $\mathbb Q(\sqrt2)$, $l=0$ by linear independence of $1,\sqrt2,\sqrt3$ over the rationals. Then $|u-v|<16$ forces $k=0$. The constant case has only $x=0$. Thus the data fix the spectral support of the question at $2$, at $0$, or at $`\{0,2\sqrt2\}`$ respectively. In the last case either first harmonic fixes the weights to halves. Frequencies of $H$ invisible to that question are unrestricted.

## 3. Isolating the visible part

The zero-time insertion gives $`\delta_{ab}=\|\mathcal D_b(Q_a)\|_2^2`$ in normalized trace. At the endpoints of its range this makes $Q_b Q_a Q_b=\epsilon Q_a$, where $\epsilon=2\delta_{ab}-1$. From the constant rows $[D,Q_a]=0$ and $[A_b,Q_a]=0$ for $b\ne a$. Since conjugations by the questions commute even for anticommuting signs, $B_a,C_a$ commute with all other questions, and $C_a$ also commutes with $Q_a$.

Put $Q=Q_a$, $B=B_a$ and $H_\pm=D\pm A_a$. The single frequencies give
$$
 4Q=[H_\pm,[H_\pm,Q]]
 =4 B^2 Q+2[\pm D+C_a,B]Q .
$$
After multiplying on the right by $Q$, the first term is even under $Q$ conjugation and the remaining term is odd. Thus $B^2=I$ and $[\pm D+C_a,B]=0$. Using both signs separates $[D,B]=0$ and $[C_a,B]=0$.

For the ordered pair set $H=D+A_a+A_b$. Direct expansion gives
$$
 S=[H,[H,Q]]=4Q+2[A_b,B]Q . \tag{1}
$$
If the pair is separate, the support at frequency two gives $S=4Q$. Thus $[A_b,B]=0$. Conjugation by $Q_b$ splits this into $[C_b,B]=[B_b,B]=0$.

## 4. Why the intermediate read settles a link

On a link, $\omega^2=8$. Every entry of $Q(t)$ has frequency zero or $\pm\omega$. At the half-period the two directions of motion agree and

```math
 L=Q(t_*)=Q(-t_*)=Q-S/4=-[A_b,B]Q/2 .
```

Therefore $`g_{ab}(H,t_*)=\|\mathcal D_b(L)\|_2^2`$. The term $-[C_b,B]Q/2$ has the same parity $\epsilon$ under $Q_b$ as the original question. The term $-[B_b,B]Q/2$ has opposite parity. These terms are orthogonal and $`\|L\|_2=1`$. This proves an exact identity **before imposing the desired midpoint outcome**,

```math
 \boxed{\left|g_{ab}(H,t_*)-\delta_{ab}\right|
 =\tfrac14\|[B_b,B_a]\|_2^2
 =1-\tfrac14\|B_b B_a+B_a B_b\|_2^2.} \tag{2}
```

The last equality uses the parallelogram identity for two unitaries. A complete change forces $[C_b,B_a]=0$ and anticommutation of the visible signs. The reverse order deals with $C_a$. This proves necessity. A change of at least $1-\eta$ bounds each squared half-defect by $\eta$, including the unwanted commutator with $C_b$, provided the timing and single-question hypotheses are exact.

Conversely, cancel the invisible terms. A single sign yields the stated cosine by anticommutation. Commuting distinct controls factor. A linked sum squares to $2I$, and conjugation by $Q_a$ replaces the sum by $B_b-B_a$. The product of these two generators has trace zero because the controls anticommute. Expanding the exponentials therefore gives $`\cos^2(\sqrt2\,t)`$ as required. Equation (2) gives the midpoint rule. This proves sufficiency.

## 5. A rival that matches every uninterrupted curve

Take $D=0$, $Q_1=Z_1,Q_2=Z_2$ on two ordinary bits and
$$
 A_1=X_1+Z_2,\qquad A_2=X_2+Z_1 .
$$
Each control alone has the correct effect. Together, each bit evolves independently with generator $X+Z$. Half of the initial $Z$ lies along the rotation axis in squared projection. Thus the observed curve is exactly $`(1+\cos(2\sqrt2\,t))/2`$ for **all** times and both orders. The visible parts $X_1,X_2$ commute. Asking about the other bit at the midpoint leaves the return intact.

Compare $A_1=X_1,A_2=Z_1 X_2$ with the same questions. The uninterrupted curves are identical. Now the midpoint reduces the final correlation from one to zero. The [numerical examples](fringes.txt) also test a single qubit with anticommuting questions, an equal mixture of the two mechanisms, a hidden drift, an omitted sign and high-frequency rivals.

The Lean result **twoFringes** checks the algebra for a commuting pair of questions from the single acceleration identities, half-period identity, returned sign, dephasing and parity inputs. It does not derive those inputs from the frequencies. The spectral argument, the case of anticommuting questions and the general physical interpretation are written arguments.

## 6. Where the proof stops

Two exact real time intervals can exclude frequencies that fit one interval. At finite precision fast rivals can approximate both. The numerical example with scale 9,668,849 misses the ideal grid by less than 0.039 in correlation while retaining the midpoint signal. A [randomized schedule](RandomTimes.md) gives a different way to test the spectrum and to state precisely what survives error. The [delayed protocol](Delays.md) removes the tracial preparation by adding measurements at different start times. Timing and control addition still require calibration. It also leaves the origin of the questions, the experimental resources and the choice of graph open.
