# Four straight lines cannot write two perfect sector records

[Back to R83](../README.md) · [Exact checks](check.py) · [Output](results.txt)

A signal pair starts in either the singlet or the triplet sector. A second pair starts in a known singlet. Can one pass through the crossings leave **both original pairs** in the input sector with certainty?

**No.** The best joint success for the two inputs, even averaged with equal priors, stays a positive distance below one. The proof establishes existence of a gap without estimating its sharp size. It allows any initial spatial order, any finite observation interval and arbitrarily close or widely separated rapidities.

## Rules

Take four qubits on straight lines with speeds increasing with $s_j=\theta_j/\pi$. Slots in the tensor product are fixed **wire labels**. At a crossing, the left incoming wire $i$ overtakes the right one $j$. The spatial ordering changes. The gate on the fixed labels is

$$
R_{ij}(d)=\frac{dI-\mathrm i P_{ij}}{d-\mathrm i},\qquad d=s_i-s_j>0 .
$$

$P_{ij}$ swaps the two spins. Any common scalar phase per gate is irrelevant here. Include every crossing between preparation and readout, with no intervening spin operations. Disjoint simultaneous crossings commute. A multiple encounter is allowed only as a sequence of adjacent crossings. Each pair crosses at most once. From any fixed initial order, the 66 reduced words of lengths zero through six give a superset of schedules. They have 24 possible final orders. No assumption that every word can be realized by straight lines is needed.

The general use of ordered nonlocal charges to constrain rational spin scattering has precedents in [Bernard and LeClair, Eq. 3.9](https://arxiv.org/pdf/hep-th/9205064#page=25). We verify the two relations used here directly, including the signs for fixed labels.

## What perfect recording requires

Use signal first, blank second. Let $S$ be the normalized antisymmetric spin pair, $T=|\uparrow\uparrow\rangle$ and $M$ the symmetric combination with one spin down. Put

$$
D=S\otimes S,\quad A=T\otimes S,\quad B=S\otimes T,\quad
C=(T\otimes M-M\otimes T)/\sqrt2 .
$$

The total gate $U$ preserves total spin and its vertical component. Perfect recording requires $UD$ proportional to $D$ and $UA$ proportional to $C$, each with a phase of modulus one. Indeed $D$ is the only double singlet. The two-triplet sector with one spin down is spanned by $T\otimes M,M\otimes T$. The initial $A$ is killed by total spin raising, so only the antisymmetric combination $C$ is available. This already tests one triplet input. By rotation symmetry the probability of a double-triplet reading is the same on every normalized triplet input.

## The spatial order is forced

Let $j\prec k$ denote current left-to-right order, $`E_j=|\uparrow\rangle\langle\downarrow|_j`$ and $Z_j=\sigma_j^z/2$. Define

$$
Q=\sum_j s_j E_j+\mathrm i\sum_{j\prec k}(E_j Z_k-Z_j E_k).
$$

At an adjacent crossing, $Q_{\rm after} R=R Q_{\rm before}$. For the two participating sites write $L=s_i E_i+s_j E_j$ and $F=\mathrm i(E_i Z_j-Z_i E_j)$. Direct multiplication gives $(L-F)R=R(L+F)$. Every spectator term involving the crossing pair uses their total raising or vertical spin, which commutes with $R$. Thus $Q_{\rm out}U=UQ_{\rm in}$.

Apply $Q$ to $D$. The result lies in the orthonormal frame $A,B,C$. In that order the squared magnitudes of the coefficients are

```math
\frac{1+(s_1-s_2)^2}{2},\qquad
\frac{1+(s_3-s_4)^2}{2},\qquad
\mathbf 1\{\text{signal and blank alternate in space}\}.
```

For the first two, each pair contributes its own rapidity difference and an imaginary term of magnitude one, divided by $\sqrt2$. The four terms between pairs contribute only to $C$. Up to sign their sum is $\mathrm i(\eta_{13}-\eta_{14}-\eta_{23}+\eta_{24})/2$, where $\eta_{ij}=1$ if $i\prec j$ and $-1$ otherwise. The parenthesis is zero except for alternating pairs, when it is $\pm2$.

From $UD\propto D$ and $UA\propto C$ we get

$$
|\langle A,Q_{\rm in}D\rangle|^2=|\langle C,Q_{\rm out}D\rangle|^2.
$$

The left side is positive, so the final order alternates and $|s_1-s_2|=1$. Equality of the two norms $`\|Q_{\rm in}D\|=\|Q_{\rm out}D\|`$ forces the initial order to alternate too.

## One polynomial excludes every remaining order

For amplitudes $v_j$ of a state with the down spin on wire $j$, the following polynomial travels unchanged through the crossings.

$$
L(t)=\sum_j v_j
\prod_{k\prec j}(t-s_k-\mathrm i)
\prod_{j\prec k}(t-s_k).
$$

Indeed, removing common factors, the two weights in label order before the crossing are $(t-s_j,t-s_i-\mathrm i)$ and after it $(t-s_j-\mathrm i,t-s_i)$. Multiplying the latter row by the one-down block of $R$ gives the former row. All other weights stay fixed.

Reflect space and negate all rapidities if necessary. This preserves every gate and makes a signal wire $X$ leftmost initially. Call the other signal wire $Y$, with $s_X=x$, $s_Y=y$. In state $A$ only the two blanks carry an amplitude. Therefore $L(x+\mathrm i)=0$.

In the final alternating order, call the blanks $a,b$ in their final spatial order and set $p=x-s_a$, $q=x-s_b$. The required amplitudes of $C$ in spatial order are $(1,-1,1,-1)/2$ up to phase. If $X$ finishes third or fourth then it overtook $Y$, so $x-y=1$. Dropping only the common phase and factor $1/2$, the required final values at the root are

| Final order | Value at $x+\mathrm i$ |
| --- | --- |
| $X,a,Y,b$ | $(p+\mathrm i)(x-y+\mathrm i)(q+\mathrm i)$ |
| $a,X,b,Y$ | $(\mathrm i-p)(q+\mathrm i)(x-y+\mathrm i)$ |
| $Y,a,X,b$ | $(q+\mathrm i)(1+\mathrm i)(p-1)$ |
| $a,Y,b,X$ | $p-1-q-pq+\mathrm i(q-1)(1-p)$ |

The first two cannot vanish. The third requires $p=1$. In the fourth the imaginary part requires $p=1$ or $q=1$, and $q=1$ makes the real part $-2$. Thus any remaining solution requires $s_a=y$, impossible at distinct rapidities.

**Even the boundary fails.** Allow equal limiting rapidities and evaluate the gates continuously at zero. In the last two rows compare the squared magnitudes of the coefficients of $t^2$ in the two normalized polynomials. The initial and final values must agree, so

$$
2((p-q)^2+4)=(p+q-1)^2+4.
$$

This follows by taking the weighted sum of $s_j-\mathrm i(\mathrm{rank}(j)-1)$, since the amplitudes sum to zero. At $p=1$ the difference reduces to $(q-2)^2+2$, a contradiction.

## A finite error bound before optimizing the crossings

For a specified geometry, put $p_D=|\langle D,UD\rangle|^2$ and $p_A=|\langle C,UA\rangle|^2$. Write $m$ for the average rapidity coordinate and put

```math
K=6+\sum_j |s_j-m|,\qquad
\Delta=\left|\sqrt{(1+(s_1-s_2)^2)/2}
-\mathbf 1\{\text{final order alternates}\}\right|.
```

Then the mean failure probability obeys

$$
1-\frac{p_D+p_A}{2}\ \ge\ \frac{\Delta^2}{8K^2}.
$$

Indeed, shift all coordinates by $-m$ without changing any gate. The corresponding $Q$ has operator norm at most $K$ by the triangle inequality, as each of six pair terms has norm at most one. The distance from $UD$ to its nearest phase multiple of $D$ is $\sqrt{2-2\sqrt{p_D}}$, and the analogous distance from $UA$ to the ray of $C$ is $\sqrt{2-2\sqrt{p_A}}$. In $\langle UA,Q_{\rm out}UD\rangle$ replace each vector by its corresponding phase multiple. The change in magnitude is $\Delta$, at most $K$ times the sum of those distances. Squaring and using $\sqrt p\ge p$ gives the bound. For example, coordinates $(1.5,0.5,-0.5,-1.5)$ in signal-then-blank label order and a nonalternating final order give at least $1/800$ mean failure. This simple estimate vanishes for the exceptional geometry treated by the polynomial test.

## Why success cannot even approach one

Suppose the two success probabilities tend to one along a sequence. Pass to a subsequence with fixed initial order and word, and with every rapidity difference converging in the extended real line. If all limits are finite, remove a common shift and apply the finite proof, including the boundary argument.

Otherwise group wires whose differences stay finite. Gates between different groups tend to the identity. The limiting one-down matrix preserves both the norm and the sum of amplitudes within each group. A group containing exactly one blank starts with sum of magnitude $1/\sqrt2$. In $C$ every such sum has magnitude an integer multiple of $1/2$. If both blanks are together, some other group starts with zero norm and cannot acquire its required nonzero amplitude. Both cases contradict the target. This proves the uniform gap by compactness. Randomizing the geometry independently of the input cannot improve the maximum mean success.

This result requires stable pairing labels and one gate law with differences of fixed wire rapidities. Repeated encounters with independently tunable phases, additional wires, different output pairs, postselection, external controls and independent many-body interactions are outside the theorem. It does not prohibit copying a classical sector label by other unitaries, and does not require copying a triplet state.

Run `python -B check.py` with SymPy. The script checks the two local matrix identities, all 24 endpoint weights, the polynomial table and coefficient contradiction. It also compares all 66 reduced words on the one-down subspace as a separate control. The limit argument is given above.
