# Three readers can pass without a common record

**Bounded Observer R531 · Mathematical draft for review**  
[Experiment and star theorem](Quantum.md) · [Minimal measurements](Character.md) · [Finite checks](complex_test.py)

Three separated readers are sufficient with the specified star measurement. Does the same conclusion follow for every perfectly calibrated measurement of the same minimum dimension?

**No.** At three bits the verifier needs only four dimensions and each reader needs one qubit. Every trial passes. The entire transcript, including individual answers, has the same distribution as with an honest uniform word. Even the verifier's density matrix is identical. Yet no two readers can extract a nonconstant perfectly agreed label by local measurements on this preparation. Each reader's best chance of predicting an unknown active answer with an advance word is exactly $(1+1/\sqrt3)/2$, about $`78.87\%`$.

This concerns the internal experiment in [Quantum.md](Quantum.md) with an arbitrary joint preparation. If the verifier is instead guaranteed to be calibrated on a specified external word on each trial, [Small.md](Small.md) gives a different conclusion. An apparatus admitting preparations for all calibrated words does not ensure those preparations occurred in the internal test.

## 1. The verifier and its calibration

Use ports $X,Y,Z$ and signs $b=\pm1$. The normalised eigenvectors of the Pauli matrices at eigenvalue $b$ are

$$
z_{X,b}=(1,b)^T/\sqrt2,\qquad
z_{Y,b}=(1,ib)^T/\sqrt2,\qquad
z_{Z,+}=(1,0)^T,\quad z_{Z,-}=(0,1)^T.
$$

For $z=(u,v)^T$ define the row

```math
T(z)=(u^3,\sqrt3\,u^2v,\sqrt3\,uv^2,v^3).
```

These entries are the coordinates of $z^{\otimes3}$ in the orthonormal basis of symmetric three-qubit states ordered by the number of ones. Stack the six rows to form $T$. Then $T^\dagger T=3I_4/2$. On the four equatorial vectors the ratio $v/u$ runs over the fourth roots of unity. Thus distinct columns are orthogonal there and their squared norms are $(1,3,3,1)/2$. The poles add one to each outer entry.

Put $`W=\sqrt{2/3}\,T`$. The stripped active measurement has effects

$$
E_{k,b}=W^\dagger|k,b\rangle\langle k,b|W.
$$

They sum to identity on four dimensions. Restore the independent anchor of [Quantum.md](Quantum.md) by multiplying these effects by $1-\tau$ and using $\tau I_4$ at port zero with sign plus, where $0<\tau<1$. The equally likely four ports use $\tau=1/4$.

**Calibration.** For an honest word $`(s,t,r)\in\{\pm1\}^3`$ at ports $X,Y,Z$ respectively, use the cubic

```math
q(u,v)=(v+su)(v+itu)
\begin{cases}
u & r=+1,\\
v & r=-1 .
\end{cases}
```

At each port it vanishes at the wrong eigenvector and has modulus one at the correct eigenvector. Write $q(u,v)=T(z)c$. Explicitly the two possibilities are

$$
c_+=\big(ist,(s+it)/\sqrt3,1/\sqrt3,0\big)^T,\qquad
c_-=\big(0,ist/\sqrt3,(s+it)/\sqrt3,1\big)^T.
$$

Both have squared norm two. Thus $\psi_{s,t,r}=c_r/\sqrt2$ gives output amplitude $q(u,v)/\sqrt3$ on that row of $W$. Each active port occurs with conditional probability $1/3$ and the sign is always right. The dimension is minimal by the independent-neighbour argument in [Character.md](Character.md).

Averaging $c_rc_r^\dagger$ over independent uniform $s,t$ removes the off-diagonal terms. Its diagonals for the two values of $r$ are $(1,2/3,1/3,0)$ and $(0,1/3,2/3,1)$. Averaging the two and dividing by two for state normalisation gives precisely $I_4/4$.

## 2. A perfect internal strategy

Let $|D_j\rangle$ be the normalised uniform superposition of the three-bit basis strings of Hamming weight $j$. Prepare on verifier and readers

```math
|\Psi\rangle=\frac12\sum_{j=0}^3|j\rangle\,|D_j\rangle .
```

The verifier marginal is $I_4/4$, exactly as in the honest uniform ensemble. Applying the active measurement isometry gives

```math
(W\otimes I)|\Psi\rangle
=\frac1{\sqrt6}\sum_{k,b}|k,b\rangle\,z_{k,b}^{\otimes3}.
```

Every active outcome therefore has probability $1/6$ given activity. On an active trial one fresh uniform role receives $k$ and measures that Pauli matrix. The two others receive zero and always answer plus. Each reader is a separate qubit. Whichever receives the active port returns $b$ with certainty. On an anchor trial all three return plus.

Compare with an honest uniform word where each reader has the same word, always returns plus on zero and returns the indicated sign on its active port. In both experiments the anchor transcript has mass $\tau$. Each specified active pair $(k,b)$ and specified role has mass $(1-\tau)/18$, with deterministic corresponding questions and individual answers. All remaining transcripts have mass zero. Further measurements of the readers can distinguish the preparations.

## 3. No nonconstant exact shared label

Before questions are sent, the marginal at any two readers is

$$
\rho_{12}=\frac16\sum_{k,b}
 (|z_{k,b}\rangle\langle z_{k,b}|)^{\otimes2}
=\frac{\Pi_{\mathrm{sym}}}{3},
$$

where $\Pi_{\mathrm{sym}}$ projects onto the symmetric two-qubit subspace. The first equality follows by tracing the active-isometry expression over its outcome register and the third reader. The second follows by summing the two signs at each port and using $\mathrm{Swap}=(I\otimes I+X\otimes X+Y\otimes Y+Z\otimes Z)/2$ and $\Pi_{\mathrm{sym}}=(I+\mathrm{Swap})/2$.

For nonzero positive effects $F,G$ at the two sites,

```math
\mathrm{Tr}[\rho_{12}(F\otimes G)]
=\frac{\mathrm{Tr}\,F\mathrm{Tr}\,G+\mathrm{Tr}(FG)}6>0.
```

Every pair of possible local outputs thus occurs with positive probability. Perfect agreement forces both local measurements to output a single constant label. A constant label cannot select a pure verifier state from the full-rank marginal. This uses the specified preparation without separately provided common randomness or communication.

## 4. How well can one reader answer in advance?

An individual reader makes one local measurement $(F_x)$ to announce a word $`x\in\{\pm1\}^3`$ before learning which port is active. Its diagnostic score is the chance that $x_k=b$, conditional on activity, with no further access to its system. Given $(k,b)$ its local state is $(I+b\sigma_k)/2$ for $\sigma_k=X,Y,Z$. Therefore

$$
p=\frac12+\frac1{12}\sum_x \mathrm{Tr}(F_x L_x),
\qquad L_x=x_X X+x_Y Y+x_Z Z.
$$

Pauli anticommutation gives $L_x^2=3I$, so $L_x\le\sqrt3 I$. As $\sum_x F_x=I_2$,

$$
p\le\frac12+\frac1{2\sqrt3}.
$$

Equality is attained by $F_x=(I+L_x/\sqrt3)/8$, which is positive, resolves identity and is supported in the positive eigenspace of $L_x$. The honest strategy answers this diagnostic with certainty.

The counterexample isolates an apparatus assumption in the common-record theorem. Exact calibration, minimum dimension and three separated readers still permit incompatible local measurements. No physical experiment is claimed.
