# A quadratic loss bound for three quantum readers

**Bounded Observer R531 · Mathematical draft for review**  
[Experiment](Inside.md) · [First extraction bound](Extraction.md) · [Finite checks](faster.py)

Each isolated reader is asked at most one active question. Can they each read out a common whole word instead? For the specified quantum experiment the probability of failure of a constructed readout is at most a constant times $n^2\ell$ at fixed anchor weight, where $n$ is the word length and $\ell$ is the test loss. The earlier estimate grew as $n^3\ell$. The improvement comes from transferring a sequence of local operations in reverse order and controlling the **sum of squared errors** during that transfer.

## Statement and scope

Use the trusted star measurement on $n+1$ dimensions, anchor weight $0<\tau<1$, and fresh uniform splitting of each active outcome among three roles. The three reader groups are separate finite quantum tensor factors with arbitrary fixed binary POVMs at each port. Their joint preparation with the instrument may be mixed and entangled. There is no external word or simultaneous response table.

For clarity, the anchor effect is $\tau I$ with sign plus. The active effects are $(1-\tau)|f_{i,y}\rangle\langle f_{i,y}|$, where $|f_{i,y}\rangle=|0\rangle/\sqrt{2n}+y|i\rangle/\sqrt2$ for $1\le i\le n$ and $y=\pm1$. On an active outcome the chosen reader gets $i$, all others receive 0. On the anchor all receive 0. The readers see only their own ports. Loss means that the three signs fail to multiply to the instrument sign.

Each local extraction writes a register with a sign word $`x\in\{\pm1\}^n`$. Define success by the projection $\Pi$ onto equal words in the three registers and the corresponding instrument ray

$$
|\psi_x\rangle=|0\rangle/\sqrt2+\sum_i x_i |i\rangle/\sqrt{2n}.
$$

This is a sum of orthogonal projections, one per common word. Its failure probability also bounds the probability that the registers disagree. Put

$$
b_n=\frac{3+\sqrt{9-8/n}}8,\qquad
A_n=2\sqrt{3(n-1)}+3,\qquad B_n=\sqrt{6(n-1)}+3 .
$$

**For any fixed common order** the local isometries constructed below satisfy

```math
1-\langle\Pi\rangle
\ \le\ \min\!\left(1,\ b_n A_n^2\,\frac{6n\,\ell}{\tau(1-\tau)}\right).
```

**For a suitably chosen common order** one may replace $A_n$ by $B_n$. This second statement is an existence guarantee. Choosing that order may require information about the preparation. All three readers may use a prescribed fixed order for the first guarantee.

At $n=16,\tau=1/2$, the coefficients of $\ell$ are about 76,522 for a fixed order and 44,273 for the chosen order, compared to 871,743 in the first estimate. These are sufficient bounds. Their optimality is open. The local readouts are alternatives to the game and may require coherent access to each device. A perfect common record can still be constant.

## 1. Convert loss to errors of actual reflections

Purify with an untouched spectator. Dilate each local sign contraction $A$ to the reflection with blocks $A,\sqrt{I-A^2},\sqrt{I-A^2},-A$ in row order on the same doubled local space for every port. Embed each reader in its first copy. This preserves the original joint statistics since only one port per site is measured. All subsequent local readouts compose with this embedding.

Write $\Psi=|0\rangle v+\sum_i |i\rangle w_i/\sqrt n$, so $`\|v\|^2+\sum_i\|w_i\|^2/n=1`$. Let $S$ be the product of the anchor reflections and $M_{ji}$ the same product with reader $j$ switched to port $i$. Then $P_{ji}=M_{ji}S$ is a local unitary at $j$. Define

```math
r_{ji}=\|M_{ji}v-w_i\|,\qquad d_{ji}=\|P_{ji}v-w_i\|,\qquad
d'_{ji}=\|P_{ji}w_i-v\|.
```

For conditional anchor loss $p$ and conditional active loss $l$, $\ell=\tau p+(1-\tau)l$. The negative anchor projector is $(I-S)/2$. The two active loss vectors at role $j$, port $i$ are $(I-yM_{ji})(v+yw_i)/(2\sqrt{2n})$. Their squared norms sum to $r_{ji}^2/(2n)$ by $M_{ji}^2=I$. Thus

```math
a^2+\frac1n\sum_i a_i^2=4p,\quad
a=\|(S-I)v\|,\quad a_i=\|(S-I)w_i\|,\qquad
\sum_{ji} r_{ji}^2=6nl .
```

We have $d_{ji}\le r_{ji}+a$ and $`d'_{ji}\le r_{ji}+a_i`$ by unitarity and $M_{ji}^2=I$.

Add one fresh local two-level system per reader, initialized in $(|0\rangle+|1\rangle)/\sqrt2$. Continue to write $v,w_i$ for the embedded vectors. Replace each $P_{ji}$ by the local reflection

```math
Q_{ji}=\begin{pmatrix}0&P_{ji}\\ P_{ji}^\dagger&0\end{pmatrix}.
```

Expansion in the two copies gives

```math
e_{ji}^2:=\|Q_{ji}v-w_i\|^2
=\frac{d_{ji}^2+(d'_{ji})^2}{2},
```

since $`\|P_{ji}^\dagger v-w_i\|=d'_{ji}`$. Let $E_Q=\sum_{ji}e_{ji}^2$. Apply the Euclidean triangle inequality to the two stacked arrays of bounds for $d,d'$ divided by $\sqrt2$. The repeated $r$ array has squared norm $6nl$ and the anchor array has squared norm $(3na^2+3\sum_i a_i^2)/2=6np$. Weighted Cauchy–Schwarz gives

$$
E_Q\le6n(\sqrt l+\sqrt p)^2\le\frac{6n\ell}{\tau(1-\tau)} .
$$

## 2. A reversed sequence gives a product of projections

Relabel the chosen common order as $1,\ldots,n$. At reader $j$ successively apply the local isometries

```math
U_{ja}u=\sum_{b=\pm1}|b\rangle\,R_{ja,b}u,\qquad
R_{ja,b}=(I+bQ_{ja})/2 .
```

Each step writes a new register and leaves previous registers alone. The $R_{ja,b}$ are complementary orthogonal projections. At a particular port $i$, denote reader $j$'s prefix by $F$ and the prefix on the next reader $k$ in cyclic order by $G$, performed in **reverse**. Identify the two lists of registers by port label. These two prefixes are comparison maps with the same codomain. The physical readout uses the forward order at every site.

For a sign list $b$ the block $F_b$ is $R_{j,i-1,b_{i-1}}\cdots R_{j1,b_1}$ and $G_b$ is $R_{k1,b_1}\cdots R_{k,i-1,b_{i-1}}$. Taking the adjoint reverses $F_b$. Different sites commute, so summing over the signs gives

$$
F^\dagger G=\sum_b F_b^\dagger G_b=D_1\cdots D_{i-1},\qquad
D_a=\sum_{b=\pm1} R_{ja,b}R_{ka,b}=(I+Q_{ja}Q_{ka})/2 .
$$

Each $D_a$ is an orthogonal projection because the two reflections act at different sites. Projections with distinct $a$ may fail to commute.

For completeness, put $u_i=v$ and $u_a=D_a u_{a+1}$ descending to $a=1$. Write $`t=\mathrm{Re}\,\langle v,v-u_1\rangle`$. Then $`2t=\|(F-G)v\|^2`$ by isometry. Orthogonality gives

```math
\begin{aligned}
t&=\sum_{a<i}\mathrm{Re}\,\langle(I-D_a)v,(I-D_a)u_{a+1}\rangle\\
&\le\left(\sum_{a<i}\|(I-D_a)v\|^2\right)^{1/2}
\left(\|v\|^2-\|u_1\|^2\right)^{1/2}.
\end{aligned}
```

The second squared factor telescopes. It is at most $2t$ because their difference is $`\|v-u_1\|^2`$. Including $t=0$, this proves

```math
\|(F-G)v\|^2\le4\sum_{a<i}\|(I-D_a)v\|^2
=\sum_{a<i}\|(Q_{ja}-Q_{ka})v\|^2=:L_{ji}^2 .
```

The last equality follows by multiplying by the unitary $Q_{ja}$. Empty prefixes have zero error.

## 3. The third reader and the cost of the complete sequence

Write $m$ for the third reader. Replace $w_i$ by $Q_{mi}v$ in each prefix. Since that operation commutes with both prefixes,

```math
\|(F-G)w_i\|\le L_{ji}+2e_{mi}.
```

Write $Z_{ji}$ for the sign operator on the newly written register. The relation $Z_{ji}U_{ji}=U_{ji}Q_{ji}$ gives $`\|U_{ji}w_i-Z_{ji}U_{ji}v\|=e_{ji}`$. Compare the same expression with prefix $F$ by substituting $G$ on both vectors. The latter prefix commutes through $U_{ji}$ and can be removed by isometry. The remaining steps at $j$ and all steps at the other readers preserve the norm and commute with $Z_{ji}$. Denoting the complete readout by $W$ gives

```math
\Delta_{ji}:=\|Ww_i-Z_{ji}Wv\|\le 2L_{ji}+2e_{mi}+e_{ji}.
```

Sum over cyclic pairs $(j,k)=(1,2),(2,3),(3,1)$. At port $a$ put $q_j=Q_{ja}v$, $\bar q=\sum_jq_j/3$, and $s_a=\sum_j e_{ja}^2$. The three pair differences each occur once. Therefore

```math
\sum_{(j,k)}\|q_j-q_k\|^2=3\sum_j\|q_j-\bar q\|^2
\le3\sum_j\|q_j-w_a\|^2=3s_a .
```

Counting how many later prefixes contain port $a$ gives

```math
\|L\|_2^2\le3\sum_{a=1}^n(n-a)s_a\le3(n-1)E_Q .
```

The array triangle inequality now gives $`\|\Delta\|_2\le2\|L\|_2+3\sqrt{E_Q}\le A_n\sqrt{E_Q}`$. If the common order sorts $s_a$ in increasing order, the weighted sum is at most $(n-1)E_Q/2$, as seen by pairing positions $a,n+1-a$. This gives $B_n$.

## 4. The projection on equal words and the right instrument ray

In one output block let the three sign words be $x_1,x_2,x_3$. Write $h_0$ for the corresponding component of $Wv$ and $h_i$ for that of $Ww_i/\sqrt n$. The block contribution to $\sum_{ji}\Delta_{ji}^2/n$ is

```math
\sum_{ji}\|h_i-x_{ji}h_0/\sqrt n\|^2
=\langle h,Hh\rangle,\qquad
H=\begin{pmatrix}3&-z^\dagger\\-z&3I_n\end{pmatrix},\qquad
z=(x_1+x_2+x_3)/\sqrt n .
```

The matrix acts on the instrument index, with identity on all residual systems. Its two extremal eigenvalues are $`3\pm\|z\|`$, with any remaining eigenvalues equal to 3. For equal words $x$, its kernel is precisely the ray $\psi_x$ in the instrument factor. For unequal words at least one coordinate sum has magnitude 1 instead of 3, so $`\|z\|^2\le9-8/n`$. On every block $H$ thus dominates $(3-\sqrt{9-8/n})(I-\Pi)$ restricted to that block. Summing over blocks yields

```math
1-\langle\Pi\rangle
\le\frac{\|\Delta\|_2^2}{n(3-\sqrt{9-8/n})}
=b_n\|\Delta\|_2^2 .
```

Combining the estimates proves both claims. This controls the probability of one joint projector. It does not require that the registers already had classical values before extraction, explain where the recovered word came from, or show that a particular device implements the constructed readout.

## Reproduction

Run the [matrix script](faster.py) with [extract.py](extract.py) in the same directory. It checks the reflection extension, reversed prefix products, projection telescoping, third-reader transfer, order estimates and the final block inequality. The examples include a mixed near-perfect preparation and incompatible measurements. These finite checks supplement the proof.
