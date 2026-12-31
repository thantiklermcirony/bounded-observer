# Two carriers distinguish control groups that reach the same pure states

Both noncommuting rows of [Closure](Closure.md) reach every pure state of one four-level carrier. They differ on **two unordered carriers**.

| Common unknown action up to phase | Protected sector dimensions | Maximum zero-error messages |
|---|---|---|
| $USp(4)$, equal steps | $10+5+1$ | **3** |
| $SU(4)$, unequal steps | $10+6$ | **2** |

An equal-step cube root and an unequal-step ninth root give examples. The exponent alone does not decide the answer. A ninth root can also have equal steps.

## Task and code

Write $H=\mathbb C^4$. Alice can prepare any state on $H\otimes H$. Bob can perform a joint measurement. Between them the same unknown group element $U$ acts on both carriers, possibly followed by their swap $F$. Each message must decode correctly for every allowed action. There is no shared ancilla, order tag or side channel. Testing all generator words is equivalent to testing their closure by continuity. No distribution over actions is assumed.

The projectors $P_\pm=(I\pm F)/2$ always work. In the adapted symplectic basis put

$$
\Omega=iY\otimes I_2,\qquad
|\omega\rangle=\frac12\sum_{a,b}\Omega_{ab}|a\rangle|b\rangle,\qquad
P=|\omega\rangle\langle\omega|.
$$

The vector is alternating. Its coefficient matrix transforms by $U\Omega U^{\mathsf T}$, equal to $\Omega$ up to a phase in the symplectic row. Thus $P_+,P_--P,P$ give three outcomes. Prepare a state in the indicated sector and measure these projectors on arrival. Either normalized sector projectors or pure representatives suffice.

## Why there are no further messages

For each message take the span of all allowed transforms of its support. A zero-error measurement acts as identity there for its own outcome and as zero for the others, since effects lie between zero and identity. These spans must be orthogonal invariant subspaces. We show that the displayed summands are irreducible. They have distinct dimensions, so no equivalent copies mix. This proves the upper bounds.

Use basis $e_1,e_2,f_1,f_2$ paired by $\Omega$. The symplectic group includes the torus with entries $z_1,z_2,\bar z_1,\bar z_2$, independent special unitary rotations within each pair $(e_i,f_i)$, and simultaneous real rotations mixing indices $1,2$ on both lists. An invariant subspace contains the weight components of each of its vectors. For example choose a diagonal element separating the finitely many weights and interpolate its spectral projections.

* In the symmetric square the eight nonzero weight lines are four squares and four products across the two pairs. The zero weight space is spanned by $e_i\odot f_i$, with $\odot$ the symmetric product. A rotation inside one pair turns a nonzero coefficient of its zero weight product into a square component. Mixing indices converts a square into a cross component and an $e_1\odot e_2$ term into a square component. Signed interchanges of pair members and of pairs supply the other lines of each kind. Rotating a square within a pair also supplies its zero weight product. Thus any nonzero subrepresentation is the whole ten-dimensional space.
* In the alternating square the four cross lines have distinct nonzero weights. The two zero weight vectors $h_i=e_i\wedge f_i$ split into the invariant sum and the difference. A simultaneous $45^\circ$ index rotation takes the difference to a combination of cross terms. Conversely rotating $e_1\wedge f_2$ gives a nonzero difference component. Interchanging pair members supplies all four cross lines, proving irreducibility of the five-dimensional complement.
* For $SU(4)$ the symmetric square remains irreducible by restriction to the symplectic subgroup. In the alternating square all six pair products have distinct characters on the full determinant-one torus. Permutations corrected by diagonal phases act transitively on these lines. This gives one irreducible six-dimensional space.

Two controls follow immediately. Every product preparation has symmetric weight at least $1/2$, and the same holds for mixtures of products. All such messages therefore share the entire symmetric orbit span. Entanglement is needed even for two perfect messages. If unrelated unknown group elements can act on the two carriers, transitivity makes the single-carrier commutant scalar. Commuting separately with each side leaves only scalars on the pair, so even entangled preparations give just one message.

## A sharp finite test of the extra line

Consider candidate coefficient matrices $(iY\otimes B)/2$ with $B$ symmetric unitary. These are maximally entangled alternating lines fixed by the active rotations. Write $\alpha=\pi r_+/n$ and $\beta=\pi r_-/n$ as in [Closure](Closure.md). For the single controlled root $G$ let $e_G$ be the probability of failing to return to the prepared candidate on applying $G\otimes G$. Then

$$
\boxed{\min_B e_G=\sin^2(\alpha-\beta).}
$$

Indeed the return amplitude is $\mathrm{Tr}(B^\dagger U_+ B U_-^{\mathsf T})/2$ from the two off-diagonal blocks. Removing phases gives $\cos\alpha\cos\beta-t\sin\alpha\sin\beta$ for a dot product $t\in[-1,1]$ of two Pauli axes. Both angles lie in $(0,\pi/2)$, so the absolute value is at most $\cos(\alpha-\beta)$. Choose the hidden $Y$ axis along $x_++x_-$ as in Closure. Transposition of the minus axis now reverses it relative to the plus axis. Taking $B=I$ in that basis attains the bound. Changing the hidden basis by $W$ replaces $I$ by $WW^{\mathsf T}$ in the original coordinates, still an allowed candidate.

For distinct steps at fixed $n$ the loss is at least $\sin^2(\pi/n)$ for **every** such candidate. At $n=9$ this is $0.1169778$ to seven decimals. A single poorly calibrated high loss cannot certify unequal steps. A low enough loss excludes them within this model. For example, under independent trials with a fixed candidate and exact preparations and readings, zero failures in 25 trials has probability at most $\cos^{50}(\pi/9)<0.05$ under unequal ninth-root steps. Choosing the candidate on the same data would require a separate selection analysis.

## General lines and finite generators

For an arbitrary alternating unit vector $v$ write $Q=|v\rangle\langle v|$. On the alternating space set $`D_g=(g\otimes g)|_{\wedge^2 H}`$. For a finite generating list $\mathcal L$, define $\tau$ as the least positive singular value of

```math
\mathcal D(X)=|\mathcal L|^{-1/2}(D_gXD_g^\dagger-X)_{g\in\mathcal L}
```

in Hilbert-Schmidt norms. Write $\Pi$ for orthogonal projection onto its kernel, the commutant. Uniformly averaging the measured line loss over this **chosen finite list** gives

```math
2\bar e=\|\mathcal D(Q)\|^2\ge \tau^2\|Q-\Pi Q\|^2.
```

In the full group $\Pi Q=I_6/6$, so $\bar e\ge5\tau^2/12$ for every alternating line, including lines with unequal Schmidt coefficients. Conversely, for any action $u$ in the closure, conjugation fixes $\Pi Q$ and preserves norms. The triangle inequality gives

```math
e_u\le 2\|Q-\Pi Q\|^2\le 4\bar e/\tau^2.
```

This also bounds the worst decoding error for $P_+,P_--Q,Q$. The symmetric sector never leaks. From the alternating complement the maximum chance of hitting $Q$ equals $`\|(I-Q)D_u^\dagger v\|^2=e_u`$. This estimate requires a valid lower bound on the actual generator gap and an upper bound on mean loss. Neither is supplied by a low empirical count alone.

[Numerical check](two.py) · [Output](two.txt). The script builds the twelve projective tetrahedral elements in the eigenbasis of $A$ and adds just one controlled root from Closure. It computes singular values directly from these finite gates. The pair commutant dimensions are three and two before even adding the swap constraint. Controls remove the root, allow independent actions, or add a gate that breaks the form. Floating-point gaps illustrate the bound and carry no interval certification.

## What the observers still supply

The pair must undergo a common transformation. The two carriers must be collected together, for example by the conservation rule in [Arrival](Arrival.md). The third outcome needs a shared calibration of the alternating line and a coherent joint preparation and readout that resolve it inside the swap-minus sector. A bare swap detector cannot resolve it. The group classification alone provides neither those devices nor their operating tolerances. No shared spatial axes or synchronized clocks enter the code once these resources are supplied.
