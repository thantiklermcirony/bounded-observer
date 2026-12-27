# What two ticks and three outcomes can determine

**Daniel John Murray · The Bounded Observer · R269 · Research draft**

[Guide](README.md) · [Exact calculation](tomography.py) · [Rational results](tomography.txt) · [Lean certificate](Record.lean) · [Equal stays](Equal.md)

## A finite result

Send two distinguishable signals, each with two internal directions, from sites $-1,+1$. Prepare independent copies of the same unknown joint direction state. Inspect the gap after every step and stop each trial at its first hit or after two ticks. Keep only **same site**, **adjacent** or **no hit**. Discard the site, tick and final directions.

For the two fixed stay probabilities below, **eight pairs of phase settings suffice to determine an arbitrary two-qubit density matrix** in the specified input basis. No smaller number of ternary settings can suffice for unrestricted mixed states. This is an exact finite result about probabilities. Eight settings means eight experimental configurations, each repeated many times.

There is a sharp contrast within the same apparatus. With identical coins and the same fixed stay probability on both carriers, no number of phase settings suffices. [Two orthogonal pure states](Equal.md) agree on every test of that kind. At a particular equal-stay setting just **one extra site flag** repairs the loss. Seven settings then suffice and six cannot, if the extra flag is available in just one setting.

Quantum walks as measurement devices are established. [Kurzyński and Wójcik](https://arxiv.org/abs/1208.1800) construct single-qubit measurements from position outcomes. [Absorption-Based Qubit Estimation in Discrete-Time Quantum Walks](https://arxiv.org/abs/2512.02186) studies coarse boundary outcomes for a single carrier. The question here is exactly which information survives this two-carrier first-hit measurement with phase-only variation. We make no claim of priority or optimality among devices with other outputs.

## 1 · Reproducible apparatus

Sites can be on a finite line away from the ends, or on a sufficiently large cycle with no wrap in the two-tick experiment. The direction order is $R,L$. On each walker apply the real coin $C$ followed by the indicated shift or stay amplitudes,

```math
C=\frac15\begin{pmatrix}3&4\\4&-3\end{pmatrix},\qquad
M_+=\alpha P_R C,\quad M_-=\alpha P_L C,\quad
M_0=i\gamma\begin{pmatrix}0&z\\\bar z&0\end{pmatrix}C .
```

Here $P_R,P_L$ project onto the two directions. At momentum $k$ the diagonal shift matrix is $D=\mathrm{diag}(e^{ik},e^{-ik})$. The off-diagonal matrix $F_z$ obeys $D^\dagger F_z=F_zD$. Thus the cross terms cancel in the norm of $(\alpha D+i\gamma F_z)C$ and $\alpha^2+\gamma^2=1$ gives unitarity.

Use $(\alpha,\gamma)=(55/73,48/73)$ on the left and $(3/5,4/5)$ on the right. The stay probability on each is $\gamma^2$. The code parametrizes these amplitudes as $((64-f^2)/(64+f^2),16f/(64+f^2))$ for $f=3,4$. Only the phase $z$ changes between settings. Keep the same phase on both ticks of a given carrier. Set

$$
(z_0,\ldots,z_7)=
\left(1,\frac{3+4i}5,\frac{4-3i}5,\frac{-3+4i}5,
\frac{3-4i}5,\frac{-4-3i}5,i,\frac{5+12i}{13}\right).
$$

Use the following eight pairs of indices in order,

$$
(7,2),\ (4,3),\ (5,7),\ (0,2),\ (7,5),\ (2,1),\ (2,0),\ (6,6).
$$

The design was selected numerically for conditioning, then certified with exact arithmetic. The phase orientation and the preparation basis must be calibrated and kept fixed. Unknown complex conjugation of the whole setup is an ambiguity. If only real and purely imaginary stay phases are used, the phase of each path at a fixed endpoint is common up to signs. The parity of the number of stays on each carrier is fixed by its displacement and tick. All effects are then real and cannot see imaginary input coordinates.

Set the signed gap to $x_2-x_1$. Accept gaps zero and one. Before first contact the gap is at least two and cannot become negative without entering the detector. The detector removes both signals, writing orthogonal records for distinct positions and ticks, then discards those labels. Interfering paths ending at the **same** tag must still be added coherently. Erasing a label coherently before that measurement could change the experiment.

## 2 · How to verify completeness

Initialize the site matrix $S_0(-1,1)=I_4$, zero elsewhere. At each tick compute

```math
T_t(x,y)=\sum_{j,k=-1}^1 (M^{(1)}_j\otimes M^{(2)}_k)S_{t-1}(x-j,y-k).
```

Retain $T_t$ as $S_t$ only at gaps larger than one. The two effects per setting are

$$
E_g=\sum_{t=1}^2\sum_{y-x=g} T_t(x,y)^\dagger T_t(x,y),\quad g=0,1.
$$

The survivor norm supplies the third effect and their sum is the identity. The data are $y_g=\mathrm{tr}(E_g\rho)$. This is the Born probability rule in a finite complex tensor model. The return law can represent the matrix operations. The unitaries, detector, tensor structure, physical frequency interpretation and repeated preparations are extra inputs.

Write the 15-vector $x$ of the first three diagonal entries of $\rho$, then the six real and six imaginary parts of its upper triangle in lexicographic order, using basis $RR,RL,LR,LL$. The fourth diagonal follows from trace one. In each effect row subtract its fourth diagonal entry from the first three diagonals and double the real and imaginary upper entries. This gives $y=b+Ax$ with $b$ the vector of fourth diagonal entries. The [calculation](tomography.py) uses integer real and imaginary parts with common denominators, then rational elimination. It checks the normalization of each entire effect matrix, including its off-diagonal entries.

**Certificate.** For $B=(A^TA)^{-1}A^T$, taken over the rationals, the [witness generator](witness.py) clears denominators and checks its two integer matrices against the literal arrays in [Record.lean](Record.lean). Lean reduces their 225 product entries in its kernel, proves their product is a strictly positive scalar times identity, lifts to real matrices and proves injectivity on all 15 real coordinates. No native decision procedure is used. The derivation of the arrays from the optical or walk model is a separate exact Python calculation. Lean is not being asked to trust a floating-point determinant.

For necessity, a ternary probability vector supplies at most two independent real coordinates. Fewer than eight settings leave a nonzero null direction on traceless Hermitian differences. The positive definite state $I/4$ can move by a sufficiently small amount either way in any such direction and stay physical. An adaptive scheme querying exact probabilities has the same obstruction along the transcript for $I/4$. The lower bound concerns the number of distinct settings on a transcript. It does not bound devices that record more outcomes. One tick cannot work with any number of these phase choices since paths do not yet recombine and the stay phase cancels from every first-step effect.

This proves both minima under the stated measurement restrictions. The same eight settings work on an open neighbourhood of the specified amplitudes. In fact, with this coin and the rational parametrization above, the sum of squared full minors after clearing denominators is a nonzero polynomial in the two real amplitude controls. Thus the exceptions have zero planar area. This argument does not classify every exceptional pair.

## 3 · When matching the two signals hides information

Now use $f=3$ on both carriers. With equal probabilities and coins, [Equal](Equal.md) gives a rank-two direction $N$ invisible at **every** pair of phases. The exact eight-setting calculation gives rank 14 on traceless differences, so in this example $N$ spans the entire null space. Any seven of the listed settings already give rank 14 in this equal experiment.

Split the adjacent response at **one** setting into “positions $(1,2)$” and “elsewhere.” No arrival time is needed. The selected event must have both carriers shift to the right on tick one, followed by a right shift of carrier one and a stay of carrier two. The first gap is two. In the basis immediately after the first coins this adds the effect

```math
q^3 p c^2\,|RR\rangle\langle RR|,\qquad q=1-p .
```

Its trace against $N$ is $q^3pc^2d$ with $d$ as in [Equal §1](Equal.md), strictly positive here since $s^2>c^2$. Thus the flag restores the missing coordinate. The exact calculation also checks this in the original input basis for all eight ways of dropping one setting. With one split in just one configuration the upper dimension bound becomes $2n+1$, so seven settings are minimal. The source of blindness is precise enough to specify a repair.

## 4 · What an observer can check

For the pure input proportional to $(1+i,2,-2i,1+3i)$ the [replay](tomography.txt) inverts the eight settings and predicts the unused pair $(1,4)$. The three probabilities are 0.0784470, 0.4281199 and 0.4934331. They agree exactly with a separate rational evaluation before rounding. Complex conjugation of this state changes at least one measured probability by 0.11666. A [second propagation](cross.py) uses position arrays and a different phase convention. All 500 synthetic states and held-out predictions agreed to within $2\times10^{-12}$ in the [replay](cross.txt).

The 16 rows have one redundant real equation. A left null row $h$ obeys $h(y-b)=0$. For uniform absolute probability error $\epsilon$, values beyond $`\epsilon\|h\|_1`$ reject this apparatus and common-state model jointly. A solution must also give a positive semidefinite density matrix. Passing these checks alone does not identify nature's implementation.

The least-squares decoder has maximum absolute row sum below 79. Thus a uniform probability error $\epsilon$ costs at most $79\epsilon$ in the 15 chosen coordinates. The inferred fourth diagonal can accumulate three errors. In an independent multinomial test on the example above the median largest coordinate error fell from 0.373 at 1,000 trials per setting to 0.0117 at a million. The simulated linear estimates can be unphysical. Calibration, coherence, detector losses and changing preparations can dominate finite-sample errors. The experiment measures an ensemble and offers no way to read out an unknown state from one copy.
