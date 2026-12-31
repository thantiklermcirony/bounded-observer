# A sharp leading constant for arbitrary separable programmes

**Bounded Observer R528 · Research proof for review**   
[Finite bounds](Record.md) · [Attainment](sharp.py) · [Contraction checks](coupling.py)

 Both signals are pure as in R527. Conditional on either signal, the programmes are finite and separable across readers. The prior $0<\mu<1$ is fixed. Write $a=1-\mu$, $e$ for the minimum one-reader programme discrimination error, and $\Delta=J(\mu)-Y$. In the limit of small deficit the sharp dimension-independent asymptote is

$$
\limsup_{\Delta\to0}\frac{e}{\sqrt{\Delta}}
\le \sqrt{\frac{2a}{\sqrt3}}.
$$

Equality in the limit is attainable. This improves the simple controlled-spin counterexample by a factor $\sqrt2$ in the error at given deficit. The proof allows noncommuting conditional programme marginals. Every norm on vector-column arrays below is the Hilbert–Schmidt norm unless marked operator norm.

## Reduction and labels

Fix Bob, signing his observables as in the triangle convention. For the product branch, the best Alice reply to any pure Bob programme $v$ gives twice the range of $\langle Z_i\rangle_v$ for $Z_i=\langle0|M_i|0\rangle$, $i=1,2,3$. Use an ordered pair $s=(i,j)$ attaining this range, with signs $i+$ and $j-$. For $g=(i,\epsilon)$ put $H_g=(I+\epsilon M_i)/2$. Thus the product deficit is at least $4\sum_{g\in s}\langle 0,v|(I-H_g)|0,v\rangle$.

Decompose both separable programmes into product vectors and absorb the square roots of all weights including the priors into the Bob columns $V$ and $W$ on product and Bell branches respectively. Write $`A=VV^*`$, $`B=WW^*`$ and $\Delta=\Delta_0+\Delta_1$ for the two prior-weighted deficits. Grant Alice the component and preparation on each branch. This is an upper bound on performance and the actual deficits dominate the optimized deficits throughout. Group the columns of $V$ by $s$ using coordinate projections $E_s$, and put $V_s=VE_s$, $V_g=\sum_{s\ni g}V_s$. For either of the associated signs

```math
\|(I-H_g)^{1/2}(|0\rangle\otimes V_s)\|^2\le \Delta_0/4.
```

For each Bell column, optimize the Alice reply for that Bob vector. Choose extreme observables. A constant caps the sum at four by the cycle cut, so near the optimum all three are spins. Their transposed cyclic differences have lengths $l_i$ and unit directions $n_i$. The Bell deficit on this column is at least
$$
3\sqrt3-\sum_i l_i+
\sum_i l_i\sum_{\epsilon=\pm1}
\langle -\epsilon,n_i;w| H_{i,\epsilon}|-\epsilon,n_i;w\rangle,
$$
where $w$ is the normalized column and $|-\epsilon,n_i\rangle$ is the normalized eigenvector of $n_i\cdot\sigma$ with eigenvalue $-\epsilon$. Indeed the second term expands the loss of alignment against that spin. Each term is nonnegative. As deficit tends to zero the $l_i$ converge uniformly to $\sqrt3$ and the $n_i$ approach the set of trines, by compactness and the equality case for triangle perimeter. Define good Bell columns by optimized deficit at most $\eta$ for a fixed sufficiently small $\eta>0$. Bad columns have total weight at most $\Delta_1/\eta$.

## A contraction coupling the two ensembles

There is a contraction $K$ from Bell column space to product column space such that

```math
\mathrm{tr}\,W^*VK=e,\qquad
\|VK\|^2\le e,\quad\|WK^*\|^2\le e.
```

Take $P$ projecting onto the positive spectrum of $A-B$ and $Q=I-P$. The optimal binary measurement gives $`e=\|PW\|^2+\|QV\|^2`$. We can impose $PVK=PW$ and $`QWK^*=QV`$. Indeed the first specifies a contractive row on $`\mathrm{ran}(V^*P)`$ since $PBP\le PAP$, and the second a contractive column on $`\mathrm{ran}(W^*Q)`$ since $QAQ\le QBQ$. For example the first specifies $`K^*V^*Px=W^*Px`$ by a norm-decreasing rule. The two prescriptions agree in their common corner because $PAQ=PBQ$. The completion is elementary. In these orthogonal splittings let the prescribed blocks be $[C,D]$ and $[C;E]$. Row and column contractivity give contractions $L,R$ with $`D=(I-CC^*)^{1/2}L`$ and $`E=R(I-C^*C)^{1/2}`$ by the same norm-decreasing rule. Use lower right block $`-RC^*L`$. The resulting matrix is the product of $\mathrm{diag}(I,R)$, the unitary

```math
\begin{pmatrix}C&(I-CC^*)^{1/2}\\(I-C^*C)^{1/2}&-C^*\end{pmatrix},
```

and $\mathrm{diag}(I,L)$. Unitarity follows by a singular value decomposition of $C$. Taking inner products separately on $P$ and $Q$ proves the trace identity and both norm bounds.

## Why six labels cost half the product mass

Put $U_s=V_sK$, $U_g=V_gK$, $U=VK$. Any two distinct ordered labels that share no signed index have conflicting signs on at least one index. For such a pair $s,t$, $`|\mathrm{tr}\,U_s^*U_t|=O(\sqrt\Delta)`$ by inserting $H_g+(I-H_g)$ in the signal-zero inner product for one conflicting sign, applying Cauchy–Schwarz, product leakage and contractivity of $K$. Distinct labels sharing a sign share exactly one. Expand the squares to obtain

```math
\sum_g\|U_g\|^2=\sum_s\|U_s\|^2+\|U\|^2+O(\sqrt\Delta).
```

Split labels into cyclic $12,23,31$ and reverse $21,32,13$. Inside each class all distinct labels conflict. The sum of the two class arrays is $U$, and their difference is $V$ times a diagonal sign matrix times $K$, of squared norm at most $a$. Thus the parallelogram identity gives

```math
\sum_g\|U_g\|^2\le a/2+3e/2+O(\sqrt\Delta).
```

## A uniform choice of spin vectors

On each good Bell column put $`p_g=(1-\epsilon(n_i)_z)/2`$ and $d_\epsilon=\min_i p_{i,\epsilon}$. At an exact trine
$$
\sqrt{d_+}+\sqrt{d_-}\ge1/2.
$$
Indeed project the vertical axis to the trine plane. Decreasing its length from one increases both minima. At unit length, up to signs and permutations, the maximum and minimum projections are $\cos\theta$ and $-\cos(\pi/3-\theta)$ for $0\le\theta\le\pi/3$. The desired sum is $\sin(\theta/2)+\sin((\pi/3-\theta)/2)$, at least its common endpoint value by concavity. Good columns satisfy the inequality up to a uniform $o_\eta(1)$ as $\eta\downarrow0$.

Use $`r_\epsilon=(\sqrt{d_\epsilon}-\eta)_+/\sum_{\pm}(\sqrt{d_\pm}-\eta)_+`$ and

```math
y_g= r_\epsilon\, \frac{(I-\epsilon n_i\cdot\sigma)|0\rangle}{2p_g},
```

setting $y_g=0$ where $r_\epsilon=0$. On good columns these are continuous functions of the three directions, $\langle y_g|0\rangle=r_\epsilon$, and $`\|y_g\|\le2+o_\eta(1)`$. On bad columns take zero. Let $Y_g$ have columns $y_g\otimes W_j$, with the relevant $y_g$ for column $j$. The Bell loss gives

```math
\sum_g\|H_g^{1/2}Y_g\|^2\le(4/\sqrt3+o_\eta(1))\Delta_1.
```

## Transfer through the programme

For each fixed $\eta$, if $e\to0$ then $`\|Y_g K^*\|=o(1)`$, uniformly in dimension. To prove this, write $W'$ for $W$ with bad columns set to zero. Thus $`\|W'K^*\|\le\sqrt e+\sqrt{\Delta_1/\eta}`$. Each spin component of $y_g$ is a continuous complex function on the compact image of all Alice spin triples with perimeter at least $3\sqrt3-\eta$ under the normalized difference map, and hence uniformly approximable by polynomials in the nine direction coordinates. For any coordinate function $`f=(n_i)_k`$ write $D_f$ for the corresponding diagonal multiplier on good columns. Some programme operator $T_f$ of bounded norm satisfies

```math
\|W'D_f-T_fW'\|=O_\eta(\sqrt\Delta).
```

Indeed for each signal basis vector $b$, the columns of $M_i(b\otimes W')$ and $`((n_i\cdot\sigma)b)\otimes W'_j`$ differ in aggregate norm by $O_\eta(\sqrt\Delta)$. Expand $b$ in the two eigendirections on each column and use $(M_i+\epsilon I)^2\le4H_{i,\epsilon}$ with the Bell loss. Extract the coordinate by the Pauli trace rule on the signal matrix blocks of $M_i$. Products of the coordinates inherit the estimate by telescoping and boundedness. Right multiplying by $`K^*`$ proves convergence to zero for each fixed polynomial, and uniform approximation finishes the claim.

## Assemble

Each ordered label appears once per sign, and $r_++r_-=1$ on each good column. Thus
$$
e=\sum_g\langle Y_g, |0\rangle\otimes U_g\rangle+O(\sqrt{e\Delta_1/\eta}).
$$
Insert $H_g+(I-H_g)$ into each inner product. The $H_g$ terms have sum bounded in absolute value by

```math
\sqrt{(4/\sqrt3+o_\eta(1))\Delta_1}\,
\sqrt{a/2+3e/2+O(\sqrt\Delta)}.
```

For the other terms move $K$ to the first argument. Their absolute sum is at most

```math
\sum_g\|Y_gK^*\|\,\|(I-H_g)^{1/2}(|0\rangle\otimes V_g)\|.
```

Since the first factors are bounded and the second $O(\sqrt\Delta)$, the preceding three displays first prove $e=O_\eta(\sqrt\Delta)$ without transfer. Now transfer applies and the last display is $o_\eta(\sqrt\Delta)$ for fixed $\eta$ as $\Delta\to0$ (here the subscript indicates fixed dependence). The bad-column term is also negligible. Divide by $\sqrt\Delta$, send $\Delta$ to zero first and $\eta$ to zero second. This proves the stated bound.

## Matching coherent example

Use a programme with orthogonal states $q,t,r$, and $`0<x<\min(1,\mu/a)`$. Conditional on product input use the two equally likely vectors $`v_\pm=\sqrt{1-x}\,q\pm\sqrt x\,t`$, with Alice told which. Conditional on Bell input use $t$ with probability $ax/\mu$ and $r$ otherwise. The weighted marginals are diagonal in this basis, and their sole common mass is $ax$ at $t$, so $e=ax$. The product ensemble decomposition matters despite these commuting marginals.

Use ideal trine vectors $n_1=Z$, $n_{2,3}=-Z/2\pm\sqrt3 X/2$ in Pauli notation. Alice chooses ideal Bell replies to this trine on the Bell branch, so each Bob setting contributes $\sqrt3$ times its alignment. Bob uses $M_1=Z$ and ideal spins on the $r$ block. For $i=2,3$ and $v=v_+,v_-$ respectively, force $M_i=-1$ on $|0,v\rangle$, and on its orthogonal complement in the $q,t$ programme block use the matrix sign of
$$
(I-P)(n_i\otimes |t\rangle\langle t|)(I-P),\qquad P=|0,v\rangle\langle0,v|.
$$
The product branch attains four by Alice picking the corresponding pair. The $t$ branch alignment for either tilted spin is
$$
b(x)=\tfrac12(x/2+\sqrt{4(1-x)+x^2/4}).
$$
Indeed the forced line contributes $x/2$ before normalization. On the complement, use the normalized projection of $|0,t\rangle$ and the vector $|1,t\rangle$. The two eigenvalues have sum $x/2$ and product $-(1-x)$, giving the displayed trace norm. Consequently

```math
\Delta=2\sqrt3\,ax(1-b(x))=\tfrac{\sqrt3}2 ax^2+O(x^3),
```

and the sharp leading constant is attained. The simpler blockwise choice of $-Z$ on each $v$ block and the trine on each $v^\perp$ gives twice the leading deficit. The improvement comes from coherently coupling the signal to the programme.
