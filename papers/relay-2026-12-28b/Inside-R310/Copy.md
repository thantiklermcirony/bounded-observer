# When the directions can be copied

**Daniel John Murray · Bounded Observer · R310 · Local derivation for review**

[Guide](README.md) · [Calculation](copy_signs.py) · [Results](copy_signs.txt)

For the ordinary R309 tests a classical device with four possible memories can copy every sign string of the common rotation, including its strongest negative turn. Four is optimal away from the exceptional angle. Keeping the same four-state spin and **choosing the last axis freely after the first two signs** separates it from every such classical device. At the exceptional angle the two extra tests already require six classical memories. Adding one reverse turn raises that minimum to eight.

## What the reader controls

Number the three original axes $1,2,3$. Each trial starts afresh. Settings are delivered one at a time, with no hint of the future word, its length or the previous transcript. For bounds involving a choice of continuations, the reader can make the choice privately after the shared prefix. Every tested setting can be sampled independently of the apparatus. Output signs leave the device. A classical device retains one of $d$ labels between calls. It can use the slot number, the current axis, that label and fresh independent randomness for the joint draw of its sign and next label. Any persistent random seed accessible to later calls counts as memory. The external transcript, slot clock, reset and sampling costs are separate. These are bounds on the number of distinguishable classical labels across a cut. The constructions allow different transition rules at different slots.

We compare the **joint probabilities of all signs** for each indicated word. The ordinary words are $ii$ and $iji$ for all $i\ne j$. At the exceptional angle add $ijji$ for $(i,j)=(1,2),(2,3)$. For a delayed test, even a decision whether to stop after the third sign stays hidden until then. In particular $iji$ and $ijji$ give the same information to the apparatus through slot two. Providing the word in advance, replaying old records to the apparatus or providing free shared randomness changes the problem.

## The sign laws

Use $I/4$, the three anticommuting involutions $A_i$ of R309 and the common rotation $`V=\cos t\,I+\sin t\,H`$, where $H$ is anti-Hermitian, squares to $-I$ and anticommutes with each $A_i$. Write $a=\cos(2t)$, $s=\sin(2t)$, $b=1-a^2$, $X_i=HA_i$. The sign operation is $V(I+xA_i)/2$. For axes $i,j,k$ and signs $x,y,z$ the first sign is fair and

```math
 \mathbb E[y\mid x]=a x\,\mathbf 1_{i=j},\qquad
 \mathbb E[z\mid x,y]=a y\,\mathbf 1_{k=j}
             -b x\,\mathbf 1_{i\ne j}\mathbf 1_{k=i}.
```

Indeed after sign $x$ the state is $(I+xF_i)/4$ with $F_i=aA_i+sX_i$. The last readout pulled back through the rotation is $B_k=aA_k-sX_k$. For $i=j$, sandwiching $F_i$ by the second projector leaves just $ay$ times that projector. For $i\ne j$, $X_i$ commutes with $A_j$ and $A_i$ anticommutes with it. The normalized state immediately before the second rotation is $(I+yA_j)(I+sxX_i)/4$. Tracing against $B_k$ gives the formula. Here $X_iA_j$ is orthogonal to all $A_k,X_k$ by the Clifford trace identities. Each nontrivial product of distinct generators among $A_1,A_2,A_3,H$ changes sign under conjugation by a generator.

At $a=0$ on $ijji$ the first three signs are independent fair bits. The fourth satisfies $w=-xyz$ with certainty. Indeed the only surviving contribution to the four-sign product starts at $X_i$, becomes $A_jX_i$ at the middle signed projection, then $-X_jA_i$ after rotation. The next signed projection gives $HA_i$ and rotation gives $-A_i$, hence mean product $-1$.

For the **ordinary words only**, R309's echo twist $V\exp(-i\beta\Omega)$ with $\Omega=iA_1A_2A_3$ has the same formulas with $b$ replaced by $b\cos(2\beta)$. The first conjugation is unchanged and the extra component of $B_i$ along $i\Omega X_i$ has zero trace against $I,A_j,X_i,X_iA_j$ for $j\ne i$. This last simplification need not hold for three distinct axes.

## A static four-label copy

Choose a uniform triple $u$ of signs with $u_1u_2u_3=1$. Keep this one label unchanged. On the first call output $u_i$. On the second draw a sign of mean $a u_j$. On the third draw a sign of mean $-b u_k$ using independent noise. Any two coordinates of $u$ are independent fair signs. For the turn $k=i$ the last mean is exactly $-b x$, independently of $y$. This proves the full ordinary laws, including the twisted case with its adjusted coefficient. At the R309 example $a=-1/2$, the common and twisted copies therefore also give the two reported binomial experiments under independent resets.

For necessity, after the first sign list the six conditional rows consisting of a constant $1$ and the three possible next means. They are $(1,a x e_i)$ with $e_i$ the coordinate vectors. These rows have rank four for $a\ne0$. They are mixtures of the $d$ fixed rows of classical responses, so $d\ge4$. At $a=0$ the ordinary tests alone need exactly two labels. Store $x$, give a fresh fair second sign and return $-x$ on the third. A single label cannot produce this perfect anticorrelation of fair signs.

Just reporting the two product means would be weaker. One fair sign $x$ stored as a bit and fresh draws of means $a x,-b x$ pass those means at every ordinary setting. They generally give the wrong second sign conditional on a turn. If even the one-sign marginals are ignored, setting $x=1$ needs no storage.

## A delayed test on the same three axes

Let $0<|a|<1$ and use the common rotation. After two different axes, ask for any of the three last axes. The conditional mean vectors are now all signed permutations of $(b,|a|,0)$. Every vector must be a mixture of the same $d$ points of the cube $[-1,1]^3$, the last response means of the classical labels. The target hull contains the centered cube of radius

$$
 r=(b+|a|)/3>1/3.
$$

Indeed the support in direction $h$ is the sorted dot product of $(b,|a|,0)$ with the absolute coordinates of $h$. It exceeds or equals the average over all permutations, $`r\|h\|_1`$.

Four points cannot do this. They would form a tetrahedron with affine barycentric coordinates $\lambda_l(v)=p_l+g_l\cdot v$. Nonnegativity on the inner cube gives $`p_l\ge r\|g_l\|_1`$. Evaluating at the corresponding outer vertex gives $1\le p_l(1+1/r)$. Summing over four vertices forces $r\le1/3$.

The obstruction tolerates errors. Suppose every tested three-sign law is within total variation $\epsilon$ of target. For any fixed prefix of target mass $1/4$, the conditional last mean changes by at most $8\epsilon$. Indeed the sum of absolute errors in its two cells plus the absolute error in the prefix mass is at most $2\epsilon$. Multiply the difference of conditional means by the target mass and apply this bound. For $\epsilon<1/4$ every prefix remains possible and its posterior on labels is independent of the last choice. Thus the classical hull contains a cube of radius at least $r-8\epsilon$ when positive. Some word must have

$$
 \mathrm{TV}\ \ge\ (|a|-a^2)/24,
$$

which is $1/96$ at $a=-1/2$. This is a worst-setting population bound. Eight labels suffice for all triples. Retain $(i,x)$, sample $y$ from its law, then retain three independent signs with the displayed conditional means for the three last axes. Return the requested entry. The exact optimum between five and eight here remains open in this calculation.

## Six labels for the exceptional tests, eight with a reciprocal turn

Here $a=0$. Cut after two calls. Let $d_i$ count labels that give a deterministic third sign on axis $i$. For each tested pair $ijji$, the alternative $iji$ requires the sign $-x$. The continuation $ji$ requires the product $zw=-xy$. Those two deterministic answers distinguish all four rows $(x,y)$. Hence their memory supports are disjoint and lie among the $d_i$ labels. At least $8-d_i$ rows have singleton support, by counting one label per row and at least one more per nonsingleton. Each singleton must give a fair third sign on $j$. Consequently

$$
 d_i\ge4,\qquad d-d_j\ge 8-d_i .
$$

The chain $(1,2),(2,3)$ requires $d_2\ge4$ and $d_1\le d$, so $d\ge6$. Adding $(2,1)$ and summing the reciprocal inequalities gives $d\ge8$.

**Six suffice for the chain.** First store $(i,x)$ and give an independent fair $y$ on the second call. Use four labels $A_{h,l}$ and two labels $B_h$, with sign indices. For $(2,3)$ store $A_{x,y}$. For $(1,2)$ with $y=+1$ store $A_{r,x}$ with a fresh fair $r$. For all remaining cases store $A_{x,1}$ if $i=2$ and $B_x$ otherwise. The table gives the third output $z$, with the fourth output $w$ in parentheses when needed. Each star draws a fresh fair $z$.

| Label | Axis 1 | Axis 2 | Axis 3 |
|---|---|---|---|
| $A_{h,l}$ | $-l$ | $-h$ ($w=lh$) | $\star$ ($w=-hlz$) |
| $B_h$ | $-h$ | $\star$ ($w=hz$) | $-h$ |

Retain only $w$ after the third call whenever a fourth can follow. In the $(1,2)$ branch with $y=+1$, the possible third call on 2 returns $-r$ and its fourth answer is $xr$. Thus even this deterministic table entry gives the required fair third sign and product. The other entries follow directly.

**Eight suffice for all turns.** Again store $(i,x)$ and give an independent fair $y$. For $i\ne j$ retain $u$ with $u_i=x$, $u_j=r$, $u_l=yr$ for the unused axis $l$ and a fresh fair $r$. The product of the three entries is $xy$. Give $z=-u_k$ and retain $w=-z\prod_l u_l$. This works for every third axis and every $ijji$ continuation. If $i=j$ use an independent uniform triple instead.

**A finite margin.** The same lower counts hold when all required full laws have total variation error less than $1/112$. Count a label in $d_i$ if one sign has probability at least $3/4$ on axis $i$. For each row call a label good if each of its two required deterministic answers has probability at least $3/4$. Good sets are disjoint. The unconditional mass in a row on other labels is at most $8\epsilon$, since the two whole-word failure probabilities sum to at most $2\epsilon$ and each bad label fails one task with probability greater than $1/4$. The row mass is at least $1/4-\epsilon$, so each row has a good label.

If a row has only one good label and it lies in $d_j$, let $u,v$ be the row's unconditional masses for that label's less and more likely third signs on $j$, including all other labels in the row. Then $u\le(u+v)/4+6\epsilon$. Yet $u\ge1/8-\epsilon$ and $v\le1/8+\epsilon$ by the target law, forcing $\epsilon\ge1/112$. Thus each singleton good label lies outside $d_j$, proving the same counting inequalities.

The calculation enumerates probabilities from the spin operations and the causal samplers. These differences certify classical storage costs within the stated interface. A larger memory, access to old settings, or a different disturbance can change the explanation of the readings. No finite table here establishes that a projected spin physically survived.

## One way to falsify a four-label explanation with finite samples

Fix the common rotation with $a=-1/2$ before acquiring data. Choose the first two axes distinct and allow any third one. These 18 ordered settings are the only ones needed for the $1/96$ obstruction. Hide each future axis from the apparatus. Require independent fresh trials with the **same** classical update rules throughout, including no carried seed between trials. Do not fit the angle to these data. Collect $N$ complete sign strings per setting, with settings randomized privately. For each setting calculate the total variation between its eight empirical frequencies and the predicted distribution. Take the largest of the 18 discrepancies.

Use a decision threshold $1/192$. Below the threshold reject the specified four-label class. Above it reject the exact target. Treat equality as inconclusive. An alternative can fall outside both classes.

For any fixed setting, total variation is the largest one-sided probability difference over the $2^8$ subsets of sign strings. The one-sided bound for independent indicator averages is $\exp(-2N\epsilon^2)$ by the same exponential estimate as in [the clock calculation](Clock.md), rescaled to range one. The union bound gives

$$
 18\cdot 256 \exp(-2 N/192^2).
$$

For $N=240367$ the bound is below 1 percent. On the simultaneous event of error less than $1/192$, the target passes and any alternative satisfying the classical lower bound fails, by the triangle inequality. This is a conservative design with 4,326,606 retained trials. Randomized scheduling must keep future settings secret, for example by independent choices and retaining the first $N$ shots in each cell. The cost in generated trials can be higher. The shorter two-device test of R309 addresses a different question. These are proposed tests without experimental data.
