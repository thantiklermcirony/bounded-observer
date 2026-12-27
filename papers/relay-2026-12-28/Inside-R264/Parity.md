# Strong interactions can leave a partner easy to recover

**R264 · A counterexample and a correction to the cost of one run**

[Guide](README.md) · [Control scores](Turns.md) · [Numerical check](parity.py) · [Output](parity.txt)

A follow-up to the ten-site experiment asked whether entangling steps beyond the Clifford gates provide a barrier against recovering the partner from earlier outputs. There is a simple family in which arbitrarily many such steps leave an exact recovery circuit intact. The relevant constraint is what the steps preserve.

## An interacting family

Choose odd $m\ge3$. Prepare

$$
\frac{|0\rangle_A |0\rangle^{\otimes m}+|1\rangle_A |1\rangle^{\otimes m}}{\sqrt2}.
$$

Let the $m$ sites that will become old outputs undergo any sequence of two-site gates

$$
e^{i\theta X_j X_k},\qquad e^{i\phi Y_j Y_k},\qquad e^{i\gamma Z_j Z_k}
$$

on chosen pairs, including overlapping bonds. Here $X,Y,Z$ are Pauli matrices. The gates may have unrelated angles. They need not commute across bonds. Even the first kind sends $|00\rangle$ to $\cos\theta|00\rangle+i\sin\theta|11\rangle$, entangled for generic angles. It conjugates $Z_j$ to $\cos(2\theta)Z_j+\sin(2\theta)Y_jX_k$. With both coefficients nonzero it lies outside the Clifford group.

Put $\bar X=X^{\otimes m}$ and $\bar Z=Z^{\otimes m}$. Every listed generator commutes with each global string because any minus sign occurs twice. Every exponential and the complete circuit $U$ therefore commute with both. The two strings anticommute with each other because $m$ is odd.

Set $|\alpha\rangle=U|0\rangle^{\otimes m}$. The new state is

$$
\frac{|0\rangle_A|\alpha\rangle + |1\rangle_A\bar X|\alpha\rangle}{\sqrt2}.
$$

The two old-output branches are in the $+1$ and $-1$ sectors of $\bar Z$. One-site actions on the old outputs, in parallel, can implement either global Pauli. Their product with the appropriate phase gives the third. These operations change correlations while leaving the target marginal untouched.

## An explicit decoder

Accumulate the parity of the $m$ outputs into a blank qubit $B$ using $m$ controlled bit flips. Then use $B$ to control a bit flip at each old output, undoing $\bar X$ on the second branch. The result factors exactly as $|\Phi\rangle_{AB}|\alpha\rangle$. The cost is **$2m$ two-qubit gates** with arbitrary wiring and one blank output qubit. Gathering separated wires is a separate cost. All elements of the phase test are fixed without learning the interaction angles.

The proof still holds if the old system is entangled with an unheld remainder within the same sector and the two branches are related by the same $\bar X$. This is a restriction on the prepared code. Generic interactions with the target or the remainder can break it. In particular it gives no efficient decoder for arbitrary mixing.

In [the checks](parity.txt) the chain evolves by six passes of all three interactions on every adjoining pair. For odd lengths three through eleven, both amplitudes and the Bell test give one. For even lengths four through ten the selected strings commute, both branches have even parity and the decoder leaves $B$ fixed at zero. The test gives $1/4$. This fails the selected decoder only. With all sites in hand and a known preparation, reversing the interactions remains an alternative.

## One use of the dynamics has a cost

In the separate ten-site search the sampled mixing circuit first takes $8n$ two-site gates. After each emission before the target it applies four times the number of remaining sites if at least two remain. For $n\ge2$ and $l$ sites left after the target, one full circuit call therefore costs

$$
G(n,l)=8n+4\sum_{k=\max(2,l+1)}^{n-1} k.
$$

For the supplied run counts, the following numbers count just these gates, with no compilation, reflection, blank-state or routing costs.

| Remaining | Gates per call | One-way calls | Retrieve | Turn and reverse |
|---:|---:|---:|---:|---:|
| 0 | 256 | 3 | 768 | 1,536 |
| 1 | 256 | 7 | 1,792 | 3,584 |
| 2 | 248 | 13 | 3,224 | 6,448 |
| 3 | 236 | 25 | 5,900 | 11,800 |

This counts a particular implementation with the full circuit used literally. It gives no lower bound for a redesigned procedure. Under a hypothetical requirement of at least $a\exp(S)$ full calls, a gate budget $B$ would require $S\le\log B-\log a-\log G$, ignoring other costs. Neither that requirement nor a conversion to a physical mass follows from the ten-site calculation.

## How far can the naming argument go?

Two purifications of a fixed density matrix are related by an isometry on the purifying supports. An accessible Bell partner is more restrictive. For a pure $ASE$, recovery of a perfect Bell pair from $S$ is equivalent to $\rho_{AE}=I_A/2\otimes\rho_E$. Necessity follows by purifying the decoder and factoring off the pure Bell pair. Sufficiency follows by purifying the product and aligning the two purifications. A specific decoder for each state need not work coherently on a family of states. This is the distinction behind the [fixed-test correction](Turns.md).
