# Can an observer mirror a record while leaving its partner alone?

**R518 · A sharp sign inequality · [Lean implication](Bridge.lean) · [Case checks](protect.py) · [Trial design](Trial.md)**

Take two labeled parts of a record. A fixed operation is asked to keep every reference direction and reflect just one of three system directions. Pick one part, axis and sign at random. Prepare it with the other part neutral. After the operation compare against the **opposite** of the requested answer. A perfect operation would give zero mean sign, hence a plus rate of one half.

**Prediction.** For the calibrated device below, the mean sign must be at least $1/12$. The plus probability is therefore at least **$13/24$**, or about 54.17%. The two signs of each of six directions are chosen uniformly and the operation must have no separate knowledge of these choices. The proof works even for a positive map that need not be a quantum channel.

## 1. What must be available

Use [the four comparison laws and finite assumptions](Four.md). Write $M(x,y)=G(Tx,y)$ for one fixed positive linear weight-preserving operation. A physical record compared with a physical record has nonnegative mean under these laws. Define a frame to consist of four physical vectors

```math
w+s a+t b+s t c,\qquad s,t\in\{-1,1\}.
```

Assume three frames $(w,r_i,s_i,c_i)$, $i=1,2,3$, with all records normalized. The three sets of four have a common average $w$. Mixing over one label at a time gives $w\pm r_i,w\pm s_i,w\pm c_i$.

The remaining four records we need are
$$
B_\epsilon=w+\epsilon_1 c_1+\epsilon_2 c_2+\epsilon_3 c_3,
\qquad \epsilon_i=\pm1,\quad\epsilon_1\epsilon_2\epsilon_3=+1 .
$$
Their availability can either be assumed or deduced as below. A sign convention change for one $s_i,c_i$ selects the other parity. The neutral control is $\beta=M(w,w)$.

## 2. A sum of sixteen nonnegative overlaps

Write $\chi=(1,-1,1)$, and abbreviate $R_i=M(r_i,r_i), S_i=M(s_i,s_i), C_i=M(c_i,c_i)$. For each $i$ average the four comparisons
$$
P_i=\mathbb E_{s,t}\ M(w+s r_i+t s_i+st c_i,\ w-s r_i-t\chi_i s_i+st\chi_i c_i).
$$
Both entries are physical. Hence $P_i=\beta-R_i-\chi_i S_i+\chi_i C_i\ge0$. Now compare the remaining four records against the permutation of them with signs $-\chi_i\epsilon_i$. Their parity is preserved because exactly two of the signs change. Averaging gives
$$
Q=\mathbb E_\epsilon M(B_\epsilon,B_{-\chi\epsilon})
=\beta-\sum_i\chi_i C_i\ge0 .
$$

Let $m$ be the actual game mean. For the reference compare $T(w+s r_i)$ to $w-s r_i$. For the system compare $T(w+s s_i)$ to $w-s\chi_i s_i$. Averaging the twelve readings gives the identity
$$
\boxed{\quad m=\beta-\tfrac16\sum_i(R_i+\chi_i S_i)
=\tfrac{\beta}{3}+\tfrac16(P_1+P_2+P_3+Q).\quad}
$$
Thus $m\ge\beta/3$. The advertised value uses $\beta=1/4$. A different neutral control changes the bound. The argument needs only bilinearity and the indicated nonnegative comparisons. [Mirror.lean](Mirror.lean) proves this inequality and connects it to the device.

## 3. The instrument can supply the four extra records

Suppose $w^2=w/4$, and each signed expression $B=B_\epsilon$ has weight one and satisfies $wB=B/4$, $B^2=B$. Here multiplication is the signed return. Because $G$ is positive definite, testing the squared comparison length of each residual suffices. Expand the residual against itself to obtain expectations on at most four independent input records. No signed vector is physically prepared.

Each $w+(B-w)/3$ is a physical mixture of the three $w+\epsilon_i c_i$. On the ray $x=w+a(B-w)$, one has $G(x,x)=(1+3a^2)/4$. Hence positive physical radii obey $a\le1$. Comparing two independent copies and normalizing the plus return gives
$$
a\longmapsto(6a+2a^2)/(5+3a^2).
$$
It increases every radius in $(0,1)$, so closure gives $B$. [Ray.lean](Ray.lean) proves a more general endpoint statement. [Bridge.experiment](Bridge.lean) joins the frame mixtures, these identities and the neutral control to the plus bound without a matrix assumption. The availability claim concerns a closed cone and places no upper bound on the number of copies needed.

## 4. A calibration from a single triangle of correlations

A shorter sufficient calibration uses the written Jordan structure theorem. Suppose each frame's four records has the identity Gram matrix and all three frames have common mean $w$. Its entries are sharp idempotents. Two orthogonal positive projections have zero Jordan product by the spectral decomposition of multiplication by one projection, whose eigenvalues are $0,1/2,1$. Thus $e=4w$ is a common unit on this corner, $`C_i^*=4c_i`$ squares to $e$, and $`G(C_i^*,C_i^*)=4`$. Here the star is just a rescaling label.

Check **one three-input number**,
$$
G(c_1 c_2,c_3)=1/16.
$$
Then $`G(C_1^* C_2^*,C_3^*)=4`$. On the corner, multiplication by a symmetry $C$ with $C^2=e$ has operator norm at most one in $G$. Indeed $C=2p-e$ for a projection $p$, and the three possible multiplication eigenvalues become $-1,0,1$. Cauchy–Schwarz forces $`C_1^* C_2^*=C_3^*`$ and cyclically by grouping. Expanding the squares now gives all the $B_\epsilon$ identities. This reduction to a single triple uses spectral facts beyond the Lean statement. The triple can be estimated by drawing uniform product labels in each frame and multiplying each contrast sign into the two recorded comparison signs.

## 5. Meaning in a four-level system

In the unit trace copy from [Four](Four.md) choose $w=I_4/4$, $r_i=\sigma_i\otimes I/4$, $s_i=I\otimes\sigma_i^{\mathsf T}/4$, $c_i=\sigma_i\otimes\sigma_i^{\mathsf T}/4$. The transpose reverses $Y$ only. These frames are ordinary product inputs. The four derived expressions are Bell projectors. Identity and full transposition each attain $m=1/12$. Thus no improvement is possible without further conditions.

In detector language let $p$ be the probability of losing the reference sign averaged over the three axes. Let $z$ be the failure probability for reflecting the system sign, measured with the reference initially neutral. Each wrong-sign probability is twice the corresponding overlap against the opposite mixed probe. Thus
$$
m=(p+z)/4,\qquad p+z\ge1/3 .
$$
For the reduced system action the singlet expectation of its normalized Choi matrix is $(3z-1)/2$ by the three Pauli correlations. The general [reference inequality](Protect.md) bounds this from below by $-3p/2$. Its singlet case gives exactly this game.

A legal joint operation can reflect both partners by transposing everything in this positive-map model. It cannot perfectly reflect one while preserving the other. The failure is about the compatibility of two sets of records. It says nothing about the handedness or dimension of physical space. A real two-axis test would miss the distinction.

If the comparison trace scale is $\tau$ rather than one, the calibrated projections normalized by $1/\tau$ still form the four frames, and $\beta=1/(4\tau)$ for a retained output. The product identities in Section 3 require rescaling, but the four-frame bound in Section 2 applies directly, giving $m\ge1/(12\tau)$.
