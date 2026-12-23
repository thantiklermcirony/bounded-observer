# A finite learner inside one square root

**Private mathematical result · 23 December 2026**  
[Exact certificate](certify.py) · [Spectrum indices](levels.txt) · [Matrix replay](body.py) · [Results](results.txt) · [Proof details](Proof.md)

One fixed eight-qubit body can record a sign, copy it, predict a comparison, detect a flipped record and recover the sign. Its only source dependence is the scalar $K=k^2$ in

$$
H_K=\sqrt{K I+A},\qquad U_K=\exp(-i T H_K),\qquad T=12\pi .
$$

Here $A$ is the **same positive definite matrix** for all sources. Its spectrum lies in $[0.09,484]$. There is no added generator outside the root. The initial body state is fixed. A clean run uses the same Hamiltonian for three consecutive waits, without gates or intermediate measurements. A bit flip deliberately inserted after a wait tests the record.

The signal and restoration are exact at the specified instants. The construction is tailored to four source values. It uses a longer wait and a wider squared spectrum than the two-level shell example. No spatial locality, permanent recording, uncalibrated time reading or origin of this matrix is implied.

## The task and the records

Pair the sources as follows. $J$ distinguishes the pairs. Within either pair the answer $x$ can have either value.

| Source contribution $K$ | Pair $J$ | Answer $x$ |
|---:|---:|---:|
| 0 | 0 | 0 |
| 33 | 0 | 1 |
| 105 | 1 | 0 |
| 273 | 1 | 1 |

Use two stage bits, one pair bit $J$, two sign carriers $M,R$, one fault indicator $D$ and two spare bits. The ready state is all zero. At each listed time the state is a computational basis vector. The stage bits encode the wait number, $J$ records the indicated pair and the spare bits are zero. The table gives $(M,R,D)$.

| Time | Clean history | Flip $R$ just after $T$ |
|---|---|---|
| $T$, before any fault | $(0,x,0)$ | $(0,x,0)$ |
| $2T$ | $(x,x,0)$ | $(0,0,1)$ |
| $3T$ | $(0,x,0)$ | $(0,x,1)$ |

At the first read the pair label can carry statistical information about the prior. Within each pair **only the record $R$ distinguishes the two cases**. At the second read, after an early flip, the *whole body state* is identical for both members of the pair. At the third read $R$ is correct again and $D$ retains the history of the fault. The source persists throughout. The body has no surviving second copy of $x$ at the middle faulty state.

**What the prediction does.** At $2T$ on the clean path, set both carriers to a test prediction $`y\in\{0,1\}`$, retaining the pair label and the rest of the body. The third read gives $(0,y,x\mathbin{\mathrm{xor}}y)$. The indicator reports whether that prediction was wrong. Reversing both carriers after $2T$ tests the wrong case using the same operation for every source. This late wrong prediction is detected and left in the record. The earlier single-bit flip is repaired. The two tests have different timing and fault models. Both writes preserve the entire energy distribution on the specified states even at fixed $K$.

## Why a single generator suffices

Let $i=0,1,2,3$ index the sources in table order, $f(i)$ its partner and $e_i$ the four unit vectors. Write $U_i=U_{K_i}$ and $\psi$ for ready. Since the $U_i$ are functions of one matrix, they commute. A word with count vector $a$ denotes the vector $\prod_i U_i^{a_i}\psi$. Words are mathematical coordinates used to specify the one body. No physical run switches sources.

The [certificate](certify.py) makes these 19 words exactly orthonormal.

- The empty word and $e_i,2e_i,3e_i$ for each source give 13 vectors.
- $e_i+e_{f(i)}$ gives two more, one per pair.
- $2e_i+e_{f(i)}$ gives the four repaired outputs.

Choose the physical basis so the first group is ready and the three clean reads. The second group is the two middle fault states, and the last group gives the repaired reads. This is one fixed choice of basis. Flipping $R$ after $T$ replaces the first word by $e_{f(i)}$. The next two steps add $e_i$ twice, giving exactly the two other groups. The collision in the middle follows from commutation. A late double flip replaces $2e_i$ by $2e_{f(i)}$, so its next word is the repaired output of the partner. This proves the comparison rule.

Every word has the same spectral weights for $A$, because only phases have changed. Those weights also give the energy distribution of any fixed $H_K$ by applying $\sqrt{K+\lambda}$ to each level. The fault and comparison tests therefore do not work by changing the initial energy statistics.

## Equal expansion moments and their cost

The two source priors are weights $2/5,3/5$ on $0,105$ and $7/8,1/8$ on $33,273$. The construction gives exactly

$$
\mathbb E\langle H_K\rangle=13,\qquad
\mathbb E\langle H_K^2\rangle=199
$$

under **both** priors, matching the original two-level calculation. Equality of these two moments does not assert equality of the full energy laws.

Writing $A=M_0^2+V$ with the old shell $M_0^2=136I-120X_M$, the correction $V$ is source-independent and indefinite. Positivity holds for the whole radicand. There are two restrictions on trying to make this change smaller.

1. At the old time $\pi/2$, keeping the entire squared spectrum in $[16,256]$ makes a perfect first sign imply complete return to ready at the second wait for these sources. A retained clean copy at the second wait is then impossible.
2. Requiring $V\ge0$ while preserving even one prior's original mean expansion leaves the ready orbit exactly unchanged.

[Proofs of both restrictions, the existence certificate and a tolerance estimate](Proof.md) explain the trade. In particular, the new observation interval $12\pi$ is 24 times the old one. A [related clock calculation](../Relational/README.md) shows why these discrete reads do not imply immunity to arbitrary uncertainty about the inspection time.

## Reproduction

Run with Python 3.12 and NumPy. Keep assertions enabled.

~~~text
python -B certify.py
python -B body.py
~~~

The first script uses NumPy only to suggest integers for an approximate inverse. Integer arithmetic and rational inequalities certify that the exact real equations have strictly positive weights. The second constructs the common body numerically, diagonalizes it anew and checks all 24 specified states, including counterfactual writes. The optional [search](search.py) uses SciPy and prints a candidate support without changing [the supplied levels](levels.txt). Tested with NumPy 2.3.5 and SciPy 1.16.3. Search output may depend on solver details. The certificate needs no optimizer or network. No Lean or experimental verification is claimed.
