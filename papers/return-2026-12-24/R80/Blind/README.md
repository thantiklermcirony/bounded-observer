# When must the first signal leave a trace?

**R80 · Daniel John Murray · Bounded Observer programme · Local mathematical study**

[Guide](../README.md) · [Earlier criterion](../../R79/Echo.md) · [Rational checker](check.py) · [Certificate](dual.json) · [Results](results.txt) · [Rival device](rival.py) · [Numbers](rival.txt) · [Lean](Blind.lean) · [Report](Lean-log.txt)

Test a meter twice. The only system passed on is a two-level reference. Never open the apparatus between the two readings. Can the first input still be guaranteed to affect the second answer?

**Yes. Five measured responses suffice under the stated instrument and source assumptions.** The transition is narrow enough to locate within one trillionth in the ideal model. That precision measures the mathematical bracket. An experiment should test a much wider margin.

## 1. Observable statement

Use the [R79 protocol](../../R79/Echo.md) or the [internal partner tests](../Device/README.md). Fix the instruments. Incoming signal qubits are independently tested, unlabelled inputs are maximally mixed, and the effective reference is fixed independently. Use stationary fresh ancillary systems, energy conservation and invariant readouts. There is no shared hidden setting, old memory access, side channel or selection on success. A carried qubit has distinct energies separated by the signal gap. The two instruments may differ. Keep all signs $s_i,r_i$.

Let $a_i,b_i,v_i$ be the half differences of mean $s_i,s_ir_i,r_i$ for opposite $Z,Y,X$ probes. Use the minimum $q$ of **$b_1,v_1,b_2,v_2,a_2$**. Define
$$
H=\Pr(s_2=+1\mid i_1=0)-\Pr(s_2=+1\mid i_1=1)
$$
for a first energy input and a fresh mixed second signal. The first energy response $a_1$ is optional.

| Minimum $q$ at least | Forced $H$ strictly greater than | In percentage points |
|---:|---:|---:|
| 0.298583372727 | 0 | 0 |
| 0.300 | 0.005841 | 0.5841 |
| 0.302 | 0.015000 | 1.5000 |
| 0.304 | 0.030105 | 3.0105 |
| 0.305 | 0.042300 | 4.2300 |
| 0.306 | 0.059280 | 5.9280 |

A conserving rival below achieves $H=0$ with **all six** responses at least 0.298583372726. The thresholds bracket the best minimum for $H=0$ or $H\le0$. They do not supply a closed form. The other rows are certified lower bounds. The older 1.152 point floor at 0.30 requires two additional checks on the travelling reference. The present 0.5841 point floor removes both.

## 2. What the first reader must pass on

Let $a^2,b^2$ be the initial reference populations. Resolve the first meter Kraus amplitudes by the shift $\ell$ in output energy $i+j+\ell$ for input $|i,j\rangle$. Include the pointer and all environment indices. As in the [two-use proof](../../R79/Second/README.md), weight by $a$ or $b$ according to $j$, then take norms in the bins $\ell\ge0$ and $\ell<0$. In input order $00,01,10,11$ the vectors are
$$
 (a,0),\quad (x,y),\quad (z,w),\quad(0,b),
 \qquad x^2+y^2=b^2,\quad z^2+w^2=a^2,\quad a^2+b^2=1 .
$$
Let $A\le a$ count only shift 0 in the first endpoint and $B\le b$ only shift $-1$ in the last. Write $a'^2=a^2-A^2$, $b'^2=b^2-B^2$. Let $R_i=\sqrt{b_i^2+v_i^2}$ and let $C$ denote the modulus of the averaged returning coherence. By the triangle inequality on signed transverse contributions and Cauchy–Schwarz on common shifts,
$$
 \sqrt2 q\le R_1\le xz+yw,\qquad
 \sqrt2 q\le R_2\le C\le (Ax+Bw)/2 .
$$
Only those two endpoint shifts contribute to coherence. With a fixed energy on the first signal, the returned ground probabilities are
$$
 P_0=A^2+y^2,\quad P_1=w^2+b'^2,\quad
 \Delta=P_0-P_1=L-X,\quad L=A^2+B^2,\quad X=x^2+w^2.
$$
**Correction to R79 Echo §4.** The term printed there as $z^2$ in $P_1$ must be $w^2$. From $10$ the ground output requires shift $-1$, the second bin. At the optimum $w^2=3/8$ and $b'=0$. The reported probabilities, direct calculation and final optimal relation $H=a_2/4$ are unchanged. The original archive is preserved for comparison.

Cauchy–Schwarz gives $2q^2\le X(1-X)$ and $8q^2\le LX$. For a proposed $d>0$ put $r_0=(4-d)/5$. If $`1/2<r_0<1`$ and $r_0(1-r_0)<2q^2$, then $`X<r_0`$, so $L>4(1-r_0)$ and $\Delta>d$. The [checker](check.py) verifies this for each row.

## 3. Account for the bias we never measure

Put $P=(P_0+P_1)/2$, $p=|P-1/2|$. Then
$$
 2p=|x^2-w^2+a'^2-b'^2|.
$$
In bounding $C$ we may take the positive orientation by reflecting the two bins and exchanging inputs, i.e. swap $x,w$ and $z,y$ and the endpoints. This preserves the preceding transverse bounds. Choose positive $r,s$ and nonnegative $k,l$ with $2r\ge l$. Apply $Ax/2\le rA^2+x^2/(16r)$, and its counterpart for $Bw/2$ with $s$. The endpoint residuals enter with coefficients $l/2-r$ and $-l/2-s$, both nonpositive. Thus
$$
 C+kR_1+lp\le
 \alpha x^2+rz^2+kxz+\beta w^2+sy^2+kyw,
\quad
 \alpha=s+\frac1{16r}+\frac l2,\qquad
 \beta=r+\frac1{16s}-\frac l2.
$$
If $\nu$ dominates all four diagonal entries and $4(\nu-\alpha)(\nu-r),4(\nu-\beta)(\nu-s)\ge k^2$, both blocks are bounded above by $\nu I$. Since the four squares sum to one, $C\le\nu-k\sqrt2 q-lp$. This procedure retains the cost of a biased return.

## 4. What the second reader cannot hide

Write $L_0,J,K,V$ for the diagonal entries of its signed $s$ observable in order $00,01,10,11$. Put
$$
 t=(J-K)/2,\quad j=(J+K)/2,\quad e=(L_0+V)/2,\quad h=(L_0-V-2t)/4 .
$$
Direct expansion gives
$$
 H=\Delta h,\qquad a_2=t+h+(P-1/2)(e-j).
$$
Here $|e|\le1-|t+2h|\le1-t-2h$. Therefore for one of the signs,
$$
 a_2\le p+(1-2p)h+(1-p)t\pm p j .
$$
Let $\lambda,\mu$ be the probability laws of the second outcomes on the two central basis states. Write $F=\sum_i\sqrt{\lambda_i\mu_i}$. Positivity bounds each central off-diagonal by the corresponding square root, so $R_2\le CF$. The last two terms of the previous bound are the signed sum of either $(\lambda-(1-2p)\mu)/2$ or $((1-2p)\lambda-\mu)/2$. Factor each difference into a sum and difference of square roots. The product of the two Euclidean norms after dividing by two is $\sqrt{(1-p)^2-(1-2p)F^2}$ in either case. This bounds the signed sum.

Suppose $h\le h_0$. Wherever $M=q-p-(1-2p)h_0>0$, squaring now requires
$$
 C^2[(1-p)^2-M^2]\ \ge\ 2q^2(1-2p).
$$
The certificate rules this out. Each row in [dual.json](dual.json) supplies a tail and a sequence of rational endpoints with four integers encoding $(r,s,k,l)$ in units of $10^{-15}$. The checker rounds $\nu$ upward and replaces $\sqrt2$ by a verified lower bound to obtain a linear upper bound $U(p)$ on $C$. The tail has $U<\sqrt2 q$ from its left endpoint onwards. Each remaining interval maps linearly to $[0,1]$. There the checker proves positivity of $U,M,1-2p,(1-p)^2-M^2$ and
$$
 2q^2(1-2p)-U^2[(1-p)^2-M^2]
$$
by positive Bernstein coefficients. The Bernstein basis is nonnegative and sums to one. Endpoints and coverage are checked in rational arithmetic. Consequently $h>h_0$ and $H>d h_0$. The optional [search](search.py) finds trial parameters numerically. Its accuracy is irrelevant once the independent checker accepts the file.

## 5. A device on the other side of the bound

Take $q=0.298583372726$. Normalize the positive vector

```math
 (0.6843495078857923,\,0.2711438860561198,\,0.4009656043320594,\,0.5453194735689222)
```

to Euclidean length one and call its entries $x,y,z,w$. Use the positive $a,b$ from §2 as the initial pure reference amplitudes. In the [R79 Kraus construction](../../R79/Echo.md) replace the four unit bin rows by $(1,0),(x/b,y/b),(z/a,w/a),(0,1)$ and the tilt by $q/X$. Completeness follows by summing the two $r$ signs to cancel cross terms and the two $s$ signs for each diagonal. The energy response is $q$ and the transverse responses are $(xz+yw)/\sqrt2$. One gets $P=1/2-p$, $p=(x^2-w^2)/2$ and $C=(ax+bw)/2$.

For the second meter set
$$
 \eta=\sqrt2 q/C,\quad D=\sqrt{(1-p)^2-(1-2p)\eta^2},\quad
 t=(1-p)(1-\eta^2)/D,\quad j=p\eta^2/D .
$$
Use diagonal signs $(L_0,J,K,V)=(2t-1,j+t,j-t,-1)$. Each effect for $(s,r)$ has diagonal $(1+s(L_0,J,K,V))/4$ componentwise. Give the central off-diagonal the geometric mean of the two middle diagonal entries times $r\exp(-is\pi/4)$, with its conjugate opposite. Other off-diagonals vanish. These positive effects sum to identity, commute with energy and can use invariant Kraus square roots. By substitution $t^2=(1-\eta^2)(1-j^2/\eta^2)$ and $`0<j<\eta^2`$. Thus $\sqrt{(1\pm j)^2-t^2}=\eta\pm j/\eta$, giving central overlap $\eta$. The two transverse responses are exactly $q$. Also $a_2=p+D>q$ and $L_0-V=2t$, hence $H=0$ exactly.

For six exactly equal responses, multiply the first $r$ by an independent sign with mean $\sqrt2q/(xz+yw)$ and increase both $L_0,V$ by $(p+D-q)/p$. This leaves $h=0$ while lowering $a_2$ to $q$. The [interval replay](rival.py) checks the strict inequalities including feasibility of that lift. Its separate numerical matrix construction checks the original device. The algebra above establishes exact equalities. Lean covers selected scalar steps, including the gap bound, the quadratic blocks, readout identities and the rival identity. The rational certificate is checked by Python.

## 6. Scope

A correlated sender can fake the optimal scores with zero trace in the [source study](../Source/README.md). That example violates independence. The [partner construction](../Device/README.md) moves the trust to known signal pairs, isolated partners and a fixed common readout. The [memory test](../Cut/README.md) can challenge a separate assumption about the capacity between meters. Passing those tests cannot prove the absence of all hidden channels.
