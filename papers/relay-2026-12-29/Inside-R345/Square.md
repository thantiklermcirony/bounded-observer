# Exactly when does a fixed square write perfectly?

**Daniel John Murray · R345 · Continuous time, one negative hopping sign and an occupation interaction**

[Guide](README.md) · [Uniform positive bonds](Static.md) · [Plotted readings](Experiment.md) · [Direct calculation](square.py) · [Results](square.txt) · [Lean](Price.lean)

A [positive uniform ring](Static.md) with a single occupied blank can approach a perfect record on a square. It never writes exactly at a finite time. The [two-layer pulse rule](Clock.md) attains certainty in discrete time. Here is an alternative requiring no switching between bonds after preparation. It needs a different Hamiltonian.

## 1. What one-particle transport cannot tell us

Number the sites left, top, right, bottom in cyclic order. Put a particle on the left and the input bit on the right, with the other two sites empty. Read the two outer sites at dimensionless time $T=Jt/\hbar$, where $J>0$ is a hopping energy. Demand that both report the original bit. There is no requirement to keep the bit fixed during evolution.

A site has two states. Let $n_i$ denote occupation. The time-independent Hamiltonian is

```math
H/J=\sum_{\{i,j\}}\left[
s_{ij} (|01\rangle\langle10|+|10\rangle\langle01|)_{ij}
+\Delta n_i n_j\right] .
```

Take three signs positive and one negative, on the bottom-left bond. Local changes of phase can move the minus sign. Its product around the loop is invariant. An equivalent description assigns phase $\pi/4$ to the hopping around every directed edge and the conjugate phase to its reverse. Both the loop phase and the two-site coupling are specified physical assumptions.

The extra energy $\Delta J$ vanishes for every one-particle state. Every one-particle measurement at every time therefore agrees for all $\Delta$, even with full phase information. Whether the bit can be recorded perfectly, and how soon, still changes with $\Delta$.

## 2. Derivation from the Hamiltonian

For bit zero the Hamiltonian takes the left state to top minus bottom, and takes that normalized combination back to the left with coupling $\sqrt2$. Hops to the right cancel. Thus the probability that neither outer site is occupied is

$$
P_0(T)=\sin^2(\sqrt2 T).
$$

For bit one, write $A=|LR\rangle$ and $h=H/J$. The vector $hA$ is a sum of four orthogonal adjacent pairs with signs. Its norm is 2. The paths through them to the opposite pair $TB$ cancel, because two go through the negative edge and two do not. Every adjacent pair has diagonal energy $\Delta$. Hence in the basis $A,hA/2$ the invariant block is

```math
\begin{pmatrix}0&2\\2&\Delta\end{pmatrix}.
```

Subtract its scalar mean and square the remainder. The result is $\Omega^2 I$, with $\Omega^2=4+\Delta^2/4$. Exponentiating gives

$$
P_1(T)=1-\frac4{\Omega^2}\sin^2(\Omega T).
$$

These are joint success probabilities, including return of the original bit. The change in propagation with particle number arises already at $\Delta=0$ in this hard-core spin model. The added term allows exact timing.

## 3. A sharp lower bound and infinitely many realizations

**Theorem.** For finite $\Delta$ and $T>0$ both probabilities equal one precisely when, for a positive odd integer $o$ and a positive integer $n$,

$$
T=\frac{o\pi}{2\sqrt2},\qquad
(\Delta o/4)^2=2n^2-o^2 .
$$

The first probability fixes the odd half-turn, and the second requires $\Omega T=n\pi$. Squaring gives the integer condition, and positivity allows the reverse implication. The right side is a nonnegative odd integer, hence at least one. In particular a perfect record at any finite time in this family requires

```math
\boxed{|\Delta|\,T\ge\sqrt2\pi}.
```

In physical units the product is the magnitude of the extra adjacent-pair energy times elapsed time, divided by $\hbar$. This is a sharp bound for this Hamiltonian, blank, readout and exact success criterion. It supplies no universal uncertainty relation or heat cost.

Starting from $(o,n)=(1,1)$ the replacement $(3o+4n,2o+3n)$ preserves $2n^2-o^2=1$. Thus $|\Delta|=4/o$ attains the lower bound at successively longer times. With $\Delta=0$ exact recording never occurs. At the same sequence of times, $\sqrt2 T$ is an odd half-turn and $2T$ approaches an integer multiple of $\pi$, so the error tends to zero.

| $o$ | $n$ | Coupling magnitude | Time $T$ |
|---:|---:|---:|---:|
| 1 | 1 | 4 | 1.110721 |
| 7 | 5 | 4/7 | 7.775045 |
| 41 | 29 | 4/41 | 45.539550 |

For a timing error $h$ at an exact setting, the two failure probabilities are bounded by $2h^2$ and $4h^2$ since $|\sin z|\le|z|$. This accounts only for timing error. It excludes disorder, losses, additional states and errors in the couplings.

The [14 Lean statements](Price-log.txt) prove the phase and integer criteria, cost, equality and family from the two success formulas. The Hamiltonian reduction is a paper proof. [The program](square.py) independently diagonalizes the full 16-state matrix and checks the displayed probabilities, both signs and 925 samples.

## 4. A favorable time can hide a failed model

The [published $`\pi`$-flux device](Experiment.md) motivated this question. The Hamiltonian above is a simplified design. Its added diagonal interaction is a choice here. We did not infer it from the laboratory.

For a direct control, use the swap time read from the plotted axes, about 21.441 ns, with $T=(\pi/2)t/\tau_{\rm swap}$. Fit no offset, amplitude or coupling. At the selected 44.18 ns point the measured pair reading is about 0.952. Both $\Delta=0$ and $\Delta=4$ give about 0.964. Yet at 32.55 ns the plotted pair reading is about **0.0366**. For $|\Delta|=4$ it cannot fall below **0.5** at any time. The difference exceeds 0.463 even if the clock is relabeled.

| Coupling magnitude | Mean absolute pair error, first 21 samples | Mean absolute pair error, all 141 | Largest absolute pair error |
|---|---:|---:|---:|
| 0 | 0.01734 | 0.08087 | 0.37388 |
| 4 | 0.33659 | 0.36513 | 0.91976 |
| 4/7 | 0.02434 | 0.17574 | 0.62432 |

These are retrospective descriptive errors. The first window covers the example and its nearest neighbors. In all three cases the left-site error averages 0.18567 across the full window. None gives a precise full account of the device. The [replay](square.txt) preserves the poor predictions.

A stronger check uses $P_1\ge\Delta^2/(16+\Delta^2)$. If a candidate in this family were required to fit the dip within 0.02 in absolute probability, then $\Delta^2/(16+\Delta^2)<1/17$, forcing $|\Delta|<1$. Testing the first three odd integers in the exact criterion excludes $o=1,3,5$. The earliest remaining exact time is at least $7\pi/(2\sqrt2)$. This conditional exclusion at one point makes no claim that any family member fits the whole trace.

## 5. Could the observer ever learn the sign?

**Within the following closed set of operations, no.** Let $Q$ assign a sign $(-1)^{n_L+n_R}$ to each string. Every hop changes that parity. Every onsite diagonal occupation product preserves it. In the real gauge above, $H(-\Delta)=-QH(\Delta)Q$ and therefore

```math
U_{-\Delta}(t)=Q\,\overline{U_\Delta(t)}\,Q.
```

This holds for every elapsed time. The map $\mathcal T(M)=Q\overline M Q$ preserves products and adjoints. It leaves all real diagonal initial states and occupation projectors unchanged, and conjugates traces. For example the probability of any history is the real trace of $K\rho K^\dagger$ with $K$ the product of the chosen propagators and successive outcome operators. In the second world the whole expression is transformed by $\mathcal T$ and gives the identical probability. A classical decision conditioned on the earlier history selects the same next operation on that branch, so induction covers adaptation. The argument includes any number of copies with this same covariance and any observer whose own interactions transform the same way. The result requires a common real hopping gauge and sign reversal of the indicated diagonal terms. An independently fixed extra diagonal energy need not respect it.

Thus an observer can build an exact recorder and still be unable to learn which of two signed interactions built it. The ambiguity includes all possible histories of this restricted experiment. An independently calibrated phase reference changes the answer.

### One additional preparation fixes the orientation

Use the existing $A=|LR\rangle$ input and also the two superpositions $(|LR\rangle\pm|LT\rangle)/\sqrt2$, with their relative phases fixed in the same gauge in both candidate worlds. Project onto $LR$ after the same delay. Call the three probabilities $y,p_+,p_-$. The overlap of $LT$ with $hA/2$ is $1/2$. The two-dimensional block therefore gives, with $z=\sin^2(\Omega T)/\Omega^2$,

$$
y=1-4z,\qquad p_\pm=\tfrac12[\cos^2(\Omega T)+(\Delta/2\mp1)^2 z].
$$

At every time with $y\ne1$ the **signed** strength follows exactly,

$$
\Delta=-4\frac{p_+-p_-}{1-y}.
$$

Only the plus preparation is necessary. Since $\cos^2(\Omega T)+\Omega^2 z=1$, we have $p_++p_-=(1+3y)/4$. Hence

$$
\Delta=\frac{1+3y-8p_+}{1-y}.
$$

The minus input is a consistency check. The transformation interchanges the two preparations up to phase. Synthesizing them entirely by the restricted controls would transform their labels along with the rest of the apparatus. This is why an independent phase convention matters.

At the perfect time $y=1$ the comparison through $LR$ loses all sign information. Near that time the division is poorly conditioned. Changing the delay is one remedy. [Sign.lean](Sign.lean) checks the product and real-trace argument and both scalar recovery formulas. The proposed additional preparations are calculations here.

### A different comparison works even at a perfect time

This blindness at a revival is specific to the chosen test. Order the adjacent pairs as $LT,TR,RB,BL$. The two orthonormal vectors $h|LR\rangle/2,h|TB\rangle/2$ have columns $(1,1,-1,1)/2$ and $(-1,1,1,1)/2$. Let $P$ be their span projector. The orthogonal two adjacent directions have energy $\Delta$. When $\Omega T=n\pi$ the adjacent-pair propagator is $\alpha P+\beta(I-P)$ with $\alpha=(-1)^n e^{-i\Delta T/2}$ and $\beta=e^{-i\Delta T}$. The entries $P_{LT,LT}=1/2$ and $P_{LT,RB}=-1/2$ suffice.

Prepare the independently phased state $(|LT\rangle+i|RB\rangle)/\sqrt2$ and read $LT$. Its probability is

$$
\frac{|(1-i)\alpha+(1+i)\beta|^2}{8}
=\frac{1+(-1)^n\sin(\Delta T/2)}{2}.
$$

On the optimal family above the opposite signs give about 0.102 and 0.898 in some order. The [full matrix calculation](square.txt) tests both signs. This preparation requires coherence between two disjoint configurations, an extra physical resource outside the original history theorem. Keeping the same observation time while changing what the observer can prepare changes the answer.
