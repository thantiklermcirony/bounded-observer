# Can two repeatable operations locate a qubit?

**Daniel John Murray · Bounded Observer R519 · 31 December 2026 · Written theorem for review**

[Guide](README.md) · [What two observers can share](Sharing.md) · [Partial returns](Near.md) · [Verification](Kernels.md)

## 1. The question

Suppose a calibrated device has four levels. Many ways exist to describe four levels as two pairs of alternatives. Does a pair of repeatable operations ever determine **which division is meant**?

Let $A,B$ be positive, trace-preserving real-linear maps on the whole Hermitian space $H_d(\mathbb C)$, $d\ge2$. They act on this same sector on every use, including conditioned inputs. Write $C=AB$, applying $B$ first. We call the operations clocks because they return after a stated number of steps. No duration or physical time standard is supplied. Require

$$
A^3=B^3=C^2=1.
$$

A full return means identity on all records. One orbit closing is insufficient. Set

```math
r(M)=\mathrm{Tr}_{\rm super}(M)/d^2,\qquad D=r(A)-r(C).
```

The numerator is the ordinary trace of a linear map on the $d^2$ real record coordinates. [Two protocols](Sharing.md) compute it from comparisons. One uses any independent spanning list. The other averages a same-preparation return over a specified ensemble, obtaining $`s(M)=(1+d\,r(M))/(d+1)`$.

**Four-level conclusion.** Under the exact return laws, if $s(A)-s(C)>1/20$, then $s(A)=2/5$ and $s(C)=1/5$. The clocks act on a common qubit and leave its entire qubit partner unchanged. The two observable algebras are determined by the clocks. At equality $1/20$ two different explanations are possible. They agree on *every* single averaged word. [The additional reading](Rivals.md) distinguishes them.

**General conclusion.** Always $D\le1/4$. Above $1/7$ the clocks identify a two-level factor and $d$ must be even. At $1/4$ they leave its whole partner untouched. The dimension-free threshold $1/7$ is sharp for recognizing this factor via the three conjugate involutions.

The four-level input can come from the exact R518 reconstruction under R514's comparison laws. That step needs a stable context, four specific preparations, their pair readings and one reused comparison. The clock theorem adds the maps and their return laws. It supplies neither these controls nor an explanation for why nature would realize the readings. It does not assume a tensor product division, complete positivity, a background space or a rotation angle.

## 2. Why lifts exist

Each of $A,B$ has a positive trace-preserving inverse, its square. A positive trace-preserving map contracts trace norm on Hermitian inputs by separating the positive and negative parts. Applying the inverse proves equality. Extreme states map bijectively to extreme states. For pure states $P,Q$, half the trace norm of their difference is $\sqrt{1-\mathrm{Tr}(PQ)}$. Thus each operation preserves transition probabilities. [Wigner's theorem](https://arxiv.org/abs/1911.06635) gives a unitary or antiunitary lift. In dimension at least two an antiunitary cannot fix every ray, as seen on two basis rays, their sum and their sum with relative phase $i$. Neither can its cube. Only unitary lifts remain. The pure projectors span the record space.

A unitary inducing identity is scalar. Unitary lifts are therefore defined up to phase. For conjugation by $U$, complexifying the real linear map gives the ordinary matrix action $U\otimes\bar U$ in row vectorization. Thus $r=|\mathrm{Tr}(U)/d|^2$.

## 3. Where the two possibilities enter

Set $C_j=A^j C A^{-j}$ for $j=0,1,2$. They square to identity. Multiplying gives $C_2 C_1 C_0=A^3B^3=1$, so $C_1 C_0=C_2=C_0 C_1$. The other pairs follow by cycling. Every word therefore reduces to $H A^j$ with $H$ one of $1,C_0,C_1,C_2$.

Choose a unitary lift $U$ of $A$. Lift $C_0$ to a Hermitian involution $X$ by removing a phase from its square. Put $Y=UXU^\dagger$, $Z=UYU^\dagger$. Then $UZU^\dagger=X$. We have $XY$ proportional to $Z$, and $XY=\lambda YX$. Conjugating $Y$ twice by $X$ gives $\lambda^2=1$. The sign is common to all three pairs. This is the familiar distinction between ordinary and projective realizations of tetrahedral symmetry. We derive the bounds here without a classification of its representations.

### Commuting lifts

Change the common sign if necessary to make $XY=Z$. The joint signs are then $+++$ and the three permutations of $+--$. Let $t$ be the dimension fraction in the first space. The other three spaces have equal dimension since $U$ cycles them. Only the first contributes to its trace. Consequently

$$
r(A)\le t^2,\quad r(C)=((4t-1)/3)^2,\quad
\frac17-D\ge\frac{(7t-4)^2}{63}.
$$

Equality is attained in dimension seven. Fix four directions and cyclically permute three others. Give $X$ positive sign on the four and signs $+--$ on the three. Use $U^\dagger X$ for the lift of $B$. The product of the three signs is positive and the cube laws hold. In dimension four, $t$ can only be $1$ or $1/4$, so $D\le1/16$.

### Anticommuting lifts

The product $XY$ is skew-Hermitian. Choose the common sign so $XY=iZ$. Let $K$ be the plus space of $Z$. Its minus space is $XK$. The unitary identification

$$
\mathbb C^2\otimes K\longrightarrow\mathbb C^d,\qquad
|0\rangle u+|1\rangle v\longmapsto u+Xv
$$

puts $X,Y,Z$ in ordinary Pauli form on the first factor. This division is intrinsic to the operations. Changes in lift phases leave the generated matrix algebra intact. Its commutant is the full algebra on $K$ by the two-by-two block equations. A second realization of these same two algebras can differ by separate basis changes, since automorphisms of a full matrix algebra are inner and the remaining change commutes with that algebra. An overall complex conjugation is also a convention if one begins with only real Jordan records.

Write $\sigma_x,\sigma_y,\sigma_z$ for the Pauli matrices. The unitary

$$
R=(I-i(\sigma_x+\sigma_y+\sigma_z))/2
$$

cycles the three in order by direct multiplication. Thus $U=R\otimes V$, since undoing $R$ leaves a unitary commuting with the three. The other lift is $(R^\dagger\sigma_x)\otimes V^\dagger$ up to phase. Since $R^3=-I$ and $U^3$ is scalar, $V$ can be rephased to have eigenvalues among $1,\omega,\omega^2$ with $\omega=\exp(2\pi i/3)$. Let their fractions be $p,q,r$.

Now $r(C)=0$ and $`|\mathrm{Tr}\,R|=1`$, giving

$$
D=|p+\omega q+\omega^2 r|^2/4=1/4-3(pq+qr+rp)/4.
$$

At the maximum $V$ is scalar. The simultaneously fixed observables are exactly $I_2\otimes H_{\dim K}$, since the two clocks then generate the full first matrix algebra. More generally the largest eigenspace of $V$ has fraction at least $p^2+q^2+r^2=1-8(1/4-D)/3$. Within it the partner is untouched. This fraction is a dimension count, with no guarantee about the population placed there by an unknown preparation.

In four levels, the partner has dimension two. Either $V$ is scalar or its two eigenvalues differ and $D=1/16$. Combining the cases proves the claim since $s(A)-s(C)=4D/5$. In the ideal case $s(B)=2/5$ is a further prediction. The same division now supplies the reference labeling needed by R518. Extending other interventions to this whole sector and preserving the identified partner still require testing.

## 4. Scope

The general idea that accessible operations can specify a tensor division has prior work, including [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043). The return conditions, sharp score thresholds and ambiguity test are the claims to check here. No priority claim is made. The word “spin” in the code means this anticommuting realization. It says nothing yet about spatial rotation, particle species or statistics.

[Cycle.lean](Cycle.lean) checks the group identities and numerical implications. [Split.lean](Split.lean) constructs the linear identification and proves how a commuting transformation acts on both copies. The lift and spectral arguments above are written proofs. [Examples](clocks.py) and [results](clocks.txt) check both signs and the boundary cases.
