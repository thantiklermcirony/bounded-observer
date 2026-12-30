# What a small energy mismatch does to a direction measurement

**Daniel John Murray · The Bounded Observer · R415 · 30 December 2026 · Mathematical draft for review**

[Study guide](README.md) · [R414 detector](../Draft-R414/Direction.md) · [R414 three levels](../Draft-R414/Three.md) · [Checks](detuning.py) · [Output](detuning.txt)

A detector compares one unknown signal with several identical references. One change to a reference energy can erase the comparison completely under exact energy conservation. With a calibrated time window the same signals can remain easy to distinguish. We can price part of the difference in a finite extra reference and predict the change when that reference travels with the others.

## 1. What is available on each trial

The path has zero energy. Supply one of the two $Y$ eigenstates with equal probability, corresponding to $z=\pm i$ in R414. The reference consists of $n$ labelled copies in a product at launch. Its energies are $0,1,\alpha$ with $\alpha=2+\delta>1$ and $\hbar=1$. In the specified real basis put
$$
 v_t=3^{-1/2}(1,e^{-it},i e^{-i\alpha t}),\qquad
 A_n=\mathbb E_t (|v_t\rangle\langle v_t|)^{\otimes n}.
$$
One unknown $t$ applies to all copies, independently of the chosen sign. It is uniform on $[-T,T]$, $T>0$. This is a timing offset about a calibrated centre. A positive elapsed time with an initial compensating phase is equivalent. Such compensation and the common preparation convention are resources. There is no reading of $t$.

We compare two classes of binary measurements. In both, the [effective effects including the controller](Context.md) must be real. Write $C=2P_{\rm correct}-1$ for the optimal bias.

* The exact detector also commutes with the total Hamiltonian. Write $`C^{\rm inv}_n`$ for this bias. The common wait drops out.
* The window detector allows every real effect on the received state. Write $C_n(T,\delta)$ for its bias. Transitions across a nonzero energy difference require extra apparatus. Section 5 gives one implementation of a selected test.

For the window detector $`C_n=\frac12\|A_n-\bar A_n\|_1`$. Indeed the difference of the two path hypotheses is $Y\otimes A_n$. Averaging it with its entrywise conjugate gives $Y\otimes(A_n-\bar A_n)/2$, with identical pairings against real effects. Its positive spectral projection is real and attains the bias. For the exact detector first remove entries between unequal energies. A real Hamiltonian alone does not ensure real effects. Simultaneously conjugating the path and reference still leaves the outcomes invariant.

Use normalized symmetric occupation vectors with $b$ middle and $c$ top excitations. Write $x=(b,c)$, $E_x=b+\alpha c$ and $P_x=3^{-n}\binom nc\binom{n-c}b$. Set $\mathrm{sinc}(s)=\sin(s)/s$ with value one at zero. The exact window formula is

```math
 \boxed{C_n(T,\delta)=2\|B\|_1,\quad
 B_{xy}=\sqrt{P_xP_y}\,\mathrm{sinc}(T(E_x-E_y)),
 \quad c_x\ {\rm even},\ c_y\ {\rm odd}.} \tag{1}
```

The norm of this rectangular matrix is the sum of its singular values. Averaging the time dependence multiplies each entry by the displayed sinc. Only opposite parities survive conjugate subtraction. Removing row and column phases $i^c$ leaves the two off-diagonal blocks with singular values twice those of $B$. Both biases are nondecreasing in $n$ by discarding a copy.

For exact conservation replace the sinc by the indicator of zero gap. Irrational $\alpha$ gives zero for every $n$. For reduced $\alpha=p/q$, a nontrivial equal-energy change is a multiple of $(-p,q)$. Even $q$ gives zero forever. Odd $q$ gives the first contrast at $n=p$, of size $2\sqrt{\binom pq}/3^p$. The only collision there is between $(p,0)$ and $(0,q)$. At $T=\pi q$ the window formula agrees exactly with the conserved answer. For fixed $n$ the window answer converges to it as $T$ grows.

## 2. A test using six copies and one path

Put $l=|11\rangle$, $r=(|02\rangle+|20\rangle)/\sqrt2$ and $D=i(|r\rangle\langle l|-|l\rangle\langle r|)$. On $k$ disjoint pairs use the **one joint** signed observable
$$
 Y\otimes\mathrm{sign}(D_1+\cdots+D_k),\qquad \mathrm{sign}(0)=0 .
$$
For a signed contraction $G$ the two effects are $(I\pm G)/2$. Zeros give a fair guess. Both imaginary factors change sign under conjugation, so the measurement is real. The individual imaginary pair readings serve only to calculate the probability. The path is used once.

At fixed offset the pair outcomes $+1,0,-1$ in this calculation have probabilities $1/6+u/2,2/3,1/6-u/2$, with $u=w\cos(\delta t)$ and $w=2\sqrt2/9$. This follows by projecting onto $l,r$ and their orthogonal complement. For three conditionally independent pairs the signed majority has mean $13u/6-u^3/2$ by expanding the three probabilities. Average **after** forming the majority. With $a=|\delta|T$, its signed bias is
$$
 b_6(a)=\frac{13w}{6}\mathrm{sinc}(a)
 -\frac{w^3}{8}\left[3\mathrm{sinc}(a)+\mathrm{sinc}(3a)\right]. \tag{2}
$$
The sign labels can be exchanged when this number is negative. With one pair the signed bias is $w\mathrm{sinc}(a)$.

For $T=100\pi$, $\delta=\sqrt2/1000$, the exact detector has success $1/2$. The six-copy test has success **0.82232**, with a numerical optimum of **0.96038** from (1). The commutator of the pair operator with the true pair Hamiltonian has norm $|\delta|$. This small difference is operationally relevant. At $a=\pi$ the majority has exactly zero bias, and beyond it the sign can reverse.

## 3. A limiting response curve with zeros and revivals

Let $n\to\infty$, $T\to\infty$ with $|\delta|T=a>0$ fixed and $|\delta|\sqrt n\to0$. Write $r=a\bmod\pi$ in $[0,\pi)$. Then
$$
 \boxed{\lim C_n(T,\delta)=D(a)=\frac{\min(r,\pi-r)}{a}.} \tag{3}
$$
The curve is one through $a=\pi/2$, zero at every positive multiple of $\pi$, and $1/3$ at $3\pi/2$. These are statements about the best allowable measurement in the joint limit.

**Upper bound.** Compare the actual preparation with an ideal one having independent phases $\theta$ uniform on a circle and $\phi$ uniform on $[-a,a]$. Its vector is $3^{-1/2}(1,e^{-i\theta},i e^{-2i\theta-i\phi})$. Conjugation shifts the wrapped law of $\phi$ by $\pi$ after reflecting the symmetric phases. The trace distance is at most the total variation distance between these wrapped laws. Full turns cancel. The remaining arc has length $2r$, density $1/(2a)$ above the constant part, and centre $0$ or $\pi$ according to the parity of $\lfloor a/\pi\rfloor$. Comparing it to its antipodal translate gives $D(a)$.

Split the wait interval into whole cells of length $2\pi$ and one remainder. On each whole cell keep $\theta=t\bmod 2\pi$ and use $\phi=\delta t'$ with $t'$ independently uniform in the same cell. On the remainder draw an independent uniform $\theta$ and keep $\phi=\delta t$. This produces the stated independent law. On a whole cell the pure-product trace distance is

```math
 \sqrt{1-(1-\tfrac89\sin^2(\delta(t-t')/2))^n}
 \le \tfrac{\sqrt{2n}}{3}|\delta|\,|t-t'|.
```

Here $\mathbb E|t-t'|=2\pi/3$. The remainder has weight at most $\pi/T$. Changing both the preparation and its conjugate therefore gives
$$
 C_n(T,\delta)\le D(a)+\frac{4\pi\sqrt{2n}}9|\delta|+\frac{2\pi}{T}. \tag{4}
$$

**Lower bound.** Take $k=\lfloor n/2\rfloor$ and the majority in section 2. At each $\cos\phi\ne0$ its mean tends to $\mathrm{sign}(\cos\phi)$ by the variance bound for independent bounded outcomes given the offset. The integral over full turns vanishes. Averaging this sign on $[-a,a]$ gives $(-1)^{\lfloor a/\pi\rfloor}D(a)$. Bounded convergence and a choice of labels give the lower limit. The same argument at $a=0$ gives one.

## 4. A quadratic threshold at fixed irrational detuning

There is a different regime when $\delta$ stays fixed. Let $A\ge2$ be any fixed even integer and take the positive root $\delta$ of $\delta^2+A\delta=1$. It is irrational and can be arbitrarily small. As $T\to\infty$,
$$
 n/T^2\longrightarrow0\ \Rightarrow\ C_n\longrightarrow0,
 \qquad
 n/T^2\longrightarrow\infty\ \Rightarrow\ C_n\longrightarrow1. \tag{5}
$$
Thus the first copy count for any fixed bias strictly between zero and one is of order $T^2$ for this family. The exact detector still gives zero with arbitrarily many copies.

**Two bounds.** For positive even $q$ and odd integer $h$, set $\epsilon=\pi(q\delta-h)$. Conjugating the reference and using symmetry of the wait changes the initial $i$ to $-i$. Shifting that trajectory by $\pi q$ aligns the two lower levels and leaves a phase error $\epsilon$ on the top. The shift costs at most $\pi q/(2T)$ in total variation. Comparing the pure products as above gives
$$
 C_n\le\frac{\pi q}{2T}+\frac{\pi\sqrt{2n}}3 |q\delta-h| . \tag{6}
$$
For **odd** positive $q$ and integer $p\ge q$ the opposite estimate is
$$
 C_n\ge |\mathrm{sinc}(T(\alpha q-p))|
 \left(1-\frac{3p^2}{2(n+1)}\right). \tag{7}
$$
To see this, pair $x$ with $x+(-p,q)$ by a partial shift on normalized occupations, zero off the simplex. This contraction pairs with $A_n-\bar A_n$ to give twice the common sinc times a constant phase and the sum of $\sqrt{P_x P_{x+(-p,q)}}$. The phase is constant since the change in $c$ is $q$. Trace norm duality gives the bound by that affinity. In three counts the shift is $(p-q,-p,q)$, a total of $p$ single transfers. The [R414 one-transfer argument](../Draft-R414/Three.md) bounds each square root of one minus affinity by $\sqrt{3/(2(n+1))}$. This follows by adding a trial, conditioning on the two affected counts' sum and using the variance of an equal binomial split. The triangle inequality for square-root vectors and squaring give (7).

**Choose the denominators.** Start $(h_0,q_0)=(0,1)$ and iterate $(h_{j+1},q_{j+1})=(q_j,Aq_j+h_j)$. The parity of $q_j$ alternates, with $h_j$ of the opposite parity. Direct substitution gives $q_j\delta-h_j=(-1)^j\delta^{j+1}$ and $q_{j+1}\delta^{j+1}+q_j\delta^{j+2}=1$, so the error is below $1/q_j$. For either parity a denominator lies within a factor $(A+1)^2$ of any sufficiently large target, since consecutive ratios are at most $A+1$.

Choose the target $n^{1/4}\sqrt T$. In the first regime use even $q_j$ in (6). Both terms are of order at most $(n/T^2)^{1/4}$ up to constants depending on $A$. In the second use odd $q_j$ and $p=2q_j+h_j$ in (7). Then $T/q_j$ and $p^2/n$ vanish. This proves (5). The same lower argument for any fixed $T>0$ gives limit one as $n$ grows. The iterated large-time and large-copy limits therefore disagree. This proof makes no uniform assertion for all irrational detunings.

## 5. Paying for the comparison with a finite ladder

The observable in section 2 preserves **nominal** energy $S=b+2c$. The true energy is $S+\delta c$. Supply an extra ladder with energies $\delta j$, $j=0,\ldots,L$, in a uniform real superposition, $L\ge k$. A constant shift may put all ladder energies above zero. For $2k$ copies at fixed $S$, the possible values of $c$ run from $\max(0,S-2k)$ to $c_{\max}=\lfloor S/2\rfloor$. The width is at most $k$.

A real energy-preserving implementation now exists. Work separately at each $S$ and $R=c+j$. For
$$
 c_{\max}\le R\le c_{\max}+L-k
$$
embed every system word in this $S$ sector by appending $j=R-c$ to it. Transfer the signed observable to this copy of the sector. Use zero on all other blocks. Each retained block has constant total energy $S+\delta R$. The embeddings use real basis vectors, and the resulting operator is a real contraction. Every retained block contributes the same original matrix elements divided by $L+1$ when the ladder has the stated phase at readout. The multiplier is exactly
$$
 \eta=1-\frac{k}{L+1}.
$$

There are two testable schedules. A ladder prepared with fixed phase at readout gives signed bias $\eta b_6(a)$ for $k=3$. Launching it together with the references gives $\eta b_6(0)$ at **every** common wait, since all components in a block acquire the same phase. Completely removing the ladder's coherence between rungs removes the majority signal. Indeed conjugating by the parity $(-1)^c$ flips every $D_i$ and hence their signed majority, so all its nonzero entries change $c$ and thus change the rung. Preparation, matching the gap and protecting the relative phase are substantive assumptions. Each trial receives a fresh preparation. [Reuse](Reuse.md) poses a separate question.

At the settings in section 2, a 48-rung ladder gives success **0.80218** with fixed readout phase and **0.81191** with common launch. At $a=\pi$ these become **0.50000** and **0.81191**. One can deliberately compare the two schedules at this zero. With 200 independent, blinded trials per schedule, classify a schedule as high when the success fraction exceeds 0.65. For true success at most 0.50 or at least 0.80 the corresponding one-sided error is at most $e^{-9}$ per schedule by [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830). This test presumes independent fresh trials, correctly centred waits, trusted sign labels, complete outcome reporting and the specified real controls. It tests those joint premises. Irrationality itself cannot be certified from finite spectral precision.

## Scope and replay

These are deductions in a finite quantum model with specified interfaces. The apparatus can provide a relative phase even if its own preparation is real. Its preparation cost and the time distribution require separate physical justification. For related energy modes see [Marvian and Spekkens](https://arxiv.org/abs/1312.0680), and for coherent ladder resources see [Åberg](https://arxiv.org/abs/1304.1060). No claim of priority is made.

[Python checks](detuning.py) compare 64 explicit density matrices with (1), test the rational and approximate resonances, integrate the majority law independently and construct a small real conserving detector. [Recorded results](detuning.txt) include the finite-window curve. All calculations are synthetic. The asymptotic arguments are written proofs awaiting independent review.
