# How far can a restricted observer predict a return?

**Daniel John Murray · R517 · A comparison-only sufficient condition for stability · Draft for review**

[Exact clock](Draft-R517/Three.md) · [Matrix estimates](R517-return.md) · [Device errors](Draft-R517/Errors.md)

The main theorem works at an exact maximum. The matrix supplement moves away from that maximum but assumes an ordinary matrix system. Here is another way to move away from the maximum. We use only the finite comparison laws, with a few extra exact identities on the records under study. Even the operation's outputs can leave their span.

**Question.** If two records nearly agree today, what entitles an observer to replace one by the other tomorrow? A map can magnify small distinctions on a narrow set. The argument uses only five directions in which the comparison device itself forces longer physical records to exist.

## 1. Additional checks on four preparations

Assume [the R514 device hypotheses](Draft-R517/Three.md) and one positive weight-preserving linear step $T$. Let $x,y=Tx,z=Ty$ be the normalized preparations. Use a fourth normalized reference $o$. Put
$$
k=1/G(o,o),\qquad e=ko,\qquad v_i=k x_i-e
$$
for $x_1=x,x_2=y,x_3=z$. Products below are the signed return $J$. Ask for

```math
e^2=e,\qquad ev_i=v_i,\qquad
v_i v_j=\frac{G(v_i,v_j)}{k}\,e\quad(1\le i\le j\le3).
```

These ten equalities are additional hypotheses. They do not require facts about the rest of the device. Each can be checked at the level of probabilities by writing its residual $R$ and requiring $G(R,R)=0$. Positive definiteness is already a consequence of the device laws. Expanding signs, products and weights uses trees with at most four independent input leaves, with no access to $Tz$. One never has to prepare a negative-weight record. In an experiment even these identities would come with error bars. This result allows error in the clock statistic while holding the identities exact.

On the span of the $v_i$, use $\langle u,v\rangle=G(u,v)/k$, with length $|v|$. Records take the form $(e+v)/k$. We have $G(e,v_i)=t(ev_i)=0$, and products of direction vectors are $\langle u,v\rangle e$. In particular we get the geometry from the checks without assuming any spatial dimension. The four records can sit in a much larger algebra. We assume neither a complete ball of available directions nor positivity of the step on unphysical inputs.

## 2. How the observer gets the missing directions

Every physical $(e+v)/k$ in this span has $|v|\le1$. For nonzero $v$, the element $a=(e-v/|v|)/2$ satisfies $a^2=a$. Pairing the record with $a^2$ gives $(1-|v|)/2\ge0$ by the device square inequality.

For two independent copies of a physical record in this span, the normalized plus return replaces its vector by
$$
v\longmapsto\frac{k+2}{k+1+|v|^2}v .
$$
Iterating increases every nonzero radius below one to one. Closure gives the unit endpoint of each already available ray. Its self-mean is $2/k$, hence $k\ge2$ as soon as we have a nonzero direction. If all three vanish, $Tx=x$ already. The proof uses endpoint existence in the closed model. It gives no promise of preparing an endpoint with finite resources.

Write $p=v_1,q=v_2,r=v_3$ and let $P=G(xy,z)$ be the sign product mean. Define $\delta=P+1/8$, $h=\sqrt{8\delta}$. Multiplication gives
$$
P=\frac{1+\langle p,q\rangle+\langle q,r\rangle+\langle r,p\rangle}{k^2},\quad
h^2=1-\frac4{k^2}+\frac4{k^2}
\left(|p+q+r|^2+\sum_{v=p,q,r}(1-|v|^2)\right).
$$
When $h\le1/16$ the parenthesis is at most $h^2$, and $1-2/k\le h^2$. Define normalized records and signed displacements
$$
c=(x+y+z)/3,\quad d=(x-y)/\sqrt3,\quad d'=(y-z)/\sqrt3=Td .
$$
Hereafter $`\|w\|=\sqrt{G(w,w)}`$ on the entire device. Thus $`\sqrt k\|c-o\|\le h/3`$. Each squared chord $|p-q|^2$ and its cyclic versions differs from 3 by at most $2h+3h^2$ by expanding $2(|p|^2+|q|^2)-|p+q|^2$. In particular $`\|d'\|^2\ge(1-h)/k`$.

All four records $c\pm d/2,c\pm d'/2$ are mixtures of $x,y,z$. Their radii $`\rho=\sqrt k\|c\pm d/2-o\|`$ and the cyclic versions satisfy
$$
|\rho-1/2|\le h/3+(2h+3h^2)/6\le3h/4 .
$$
The first term bounds the center offset and the second uses $|\sqrt u-1|\le|u-1|$ for the squared chord divided by 3. Thus each mixture is $(1-\rho)o+\rho a$ for a physical endpoint $a$ by the ray argument. The same statement holds for $c$ with radius at most $h/3$, including $c=o$.

## 3. A bound without access to the full ball

**Theorem.** In this model the following estimate holds in the derived comparison norm,

```math
\boxed{\|T^3x-x\|\le15\sqrt h=15(8\delta)^{1/4}.}
```

The constant is conservative. The power is optimal for this class by the [positive qubit maps](R517-return.md) on a full ball with $k=2$. The estimate bounds the change in every subsequent single comparison mean against a fixed physical record by Cauchy–Schwarz. It need not bound all future interventions.

**Proof.** Write $m=2Tc-To$ and $n=2c-o$. Since $T$ preserves physical records, for each sign
$$
m\pm d'=2T(c\pm d/2)-To=(1-2\rho)To+2\rho Ta .
$$
The distance to $Ta$ is at most $3h$, since every physical normalized record has norm at most one. Likewise $n\mp d'$ is within $3h$ of a physical endpoint, using $c\mp d'/2$. Hence

```math
\|m\pm d'\|\le1+3h,\quad
G(m\pm d',n\mp d')\ge-6h-9h^2
```

by nonnegative overlap of physical records and the triangle inequality. Add the two signs in the squared norms and the two overlaps. This gives

```math
\|m\|^2\le(1+3h)^2-\|d'\|^2,\qquad
G(m,n)\ge\|d'\|^2-6h-9h^2 .
```

Also $`\|n\|^2=1/k+4\|c-o\|^2`$ by orthogonality. Therefore

```math
\begin{aligned}
\|m-n\|^2
&\le1-2/k+(18+3/k)h+(27+4/(9k))h^2\\
&\le22h
\end{aligned}
```

for $h\le1/16$. The central ray gives $`\|Tc-To\|\le2h/3`$, even if the step greatly amplifies other directions. Finally

```math
\|T^3x-x\|=3\|Tc-c\|\le3(\sqrt{22h}+h)\le15\sqrt h .
```

For larger $h$ the norm difference is at most two so the stated result holds throughout.

**Why this matters.** Extending the operation to an entire ball could assume access to directions no observer can produce. Here four mixtures and their center supply all the directions used. The reference need only act as a unit after rescaling on the generated records.

## 4. A stronger estimate in a restricted unit ball

For $k=2$ suppose the device acts on a radially closed subset of a unit ball in the coordinates above, including its center. This holds for instance if the same product rule holds on the whole record space. Write the step as $v\mapsto Lv+b$ and write $C=(p+q+r)/3$, $D=(p-q)/\sqrt3$. Then
$$
|C|\le h/3,\quad |LC|\le2|C|,\quad |LD|^2\ge1-h .
$$
The two extended mixture directions give $|b+2LC\pm LD|\le1+3h$. The parallelogram identity yields $|b+2LC|^2\le(7+9h)h\le(11/4)^2h$. Thus $|b+LC-C|\le(11/4)\sqrt h+h\le3\sqrt h$ when $h\le1/16$. In a qubit the return trace distance is at most $(9/2)\sqrt h$ even when only a restricted set is available.

[Radius.lean](Radius.lean) checks this geometric step in four declarations, culminating in **Inside517.Radius.affineRadius**. It takes the radial, membership and scalar bounds as inputs. [Compiler report](Radius-log.txt). The comparison derivation of the inputs and the general estimate in Section 3 are written proofs. This separate file was compiled and checked for dependencies outside the main package's two comparison runs.

## 5. Scope

The local conditions concern a reference and three preparations. They could be exact in a model while the statistic varies. They may also fail. A useful follow-up would control errors in these tests with the actual intervening operation included. The hidden-label example in [Section 6 of the matrix supplement](R517-return.md) explains why nearly passing a different set of tests confined to comparisons may still fail to control a gate.

[Example calculations](R517-rays.py) · [Output](R517-rays.txt). AI tools assisted with this research draft, its formal support and checks. No physical experiment or independent review is claimed.
