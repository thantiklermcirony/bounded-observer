# What can be recovered from the two records?

[R504 guide](README.md) · [Central argument](Keeper.md)

[Calculation](undo.py) · [Transcript](undo.txt)

A device copies a classical bit into two real two-level systems. A good copy by itself guarantees no useful shared reference. A second experiment tests how well the two systems retain the difference between the superpositions $+$ and $-$. **Together these experiments give a sharp lower bound on the strength of a reference the device can prepare.** A single predetermined input needs a different bound.

## The two experiments

Use a fixed real quantum channel $C$ from one two-level system to $AB$. Its ideal classical outputs are $00$ for $0$ and $11$ for $1$. Write $C(v)$ for the output on the unit vector $v$, and define
$$
e=1-\tfrac12\bigl(\langle00|C(0)|00\rangle+\langle11|C(1)|11\rangle\bigr).
$$
Here $e$ charges every failure to produce the right pair, even a pair agreeing on the wrong answer. Put $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$, $\rho_\pm=C(\pm)$. For a fixed recovery channel $L$ acting only on $AB$, measure

```math
d=\tfrac12\|L(\rho_+)-L(\rho_-)\|_1.
```

The best binary decision after recovery succeeds with equal-prior probability $(1+d)/2$. The positive spectral subspace of the difference attains this by maximizing the trace against an effect between zero and the identity. An achieved decision bias can replace $d$ in every lower bound below. Perfect sign readout tests just two inputs. It does not establish reversibility on all states. The recovery may use both records together, on trials separate from reference production.

Let $X$ exchange the basis vectors, $Z=\mathrm{diag}(1,-1)$, $R=XZ$, $W=R\otimes R$, $t_\pm=\mathrm{Tr}(W\rho_\pm)$ and $`[u]_+=\max(0,u)`$. Define

```math
G=\sqrt{[d^2-1+[1-2e]_+^2]_+}.
```

For $e\le1/2$ this is $`\sqrt{[d^2-4e(1-e)]_+}`$. Use an upper bound on $e$ and a lower bound on $d$ if they are uncertain.

## One reference without selecting a better input

Choose a fair sign, prepare that input and apply $Z_A=Z\otimes I$ to the output for the minus sign only. Discard the sign. The resulting state $\sigma=(\rho_++Z_A\rho_- Z_A)/2$ satisfies
$$
\max(|t_+|,|t_-|)\ \ge\ |m|\ \ge\ G,\qquad
m=\mathrm{Tr}(W\sigma)=(t_+-t_-)/2.
$$
Both bounds are sharp together for every pair $(e,d)$. When $G>0$, the ordinary local comparison $l=\mathrm{Tr}((X\otimes X)\sigma)$ has the same sign as $m$ and $|l|\ge G$. Thus the sign can be calibrated on separate repeats. In the R503 single-target task an independent reference of this kind allows success at least $(1+sG)/2$ on a target of strength $s$ once oriented. The sign inference uses the device tests in addition to the measured local comparison.

For example, $e=0.10$ and $d=0.65$ guarantee $|m|\ge0.25$. At the same copying error, $d=0.60$ is consistent with both prepared signs having zero reference strength.

## Proof

Take orthonormal real isometry columns $x,y$ in $AB\otimes E$ for the channel, tracing out $E$. Stacking the real Kraus operators gives these columns. Write $D$ for half the trace norm of the difference of their $E$ marginals. In the state $(|0\rangle x+|1\rangle y)/\sqrt2$ the observables
$$
Z_{\rm flag}\otimes I_{AB}\otimes M_E,\qquad
X_{\rm flag}\otimes O_{AB}\otimes I_E
$$
can have means $D,d$ respectively. Take the sign of the memory difference for $M$ and pull the optimal recovered decision observable back through $L$ for $O$. They are symmetric contractions. The two displayed observables anticommute, so the square of their linear combination with coefficients $D,d$ is at most $(D^2+d^2)I$. Comparing its mean with its root mean square gives $D^2+d^2\le1$.

For either $B=W$ or $B=X\otimes X$, set $v=\langle x,(B\otimes I)y\rangle$, equal to $m$ or $l$ respectively. Both operators take $11$ to $00$. Write
$$
x=|00\rangle a+x',\qquad (B\otimes I)y=|00\rangle b+y'
$$
with remainders perpendicular to the $00$ row. The vectors $a,b$ are the original correct rows and are the same in both choices. Let $z=\langle a,b\rangle$. Write $D_0$ for half the trace norm of $aa^T-bb^T$ and $D_r$ for half the trace norm of the difference of the remainders' memory marginals. Then
$$
D_0^2+z^2=(1-e)^2,\qquad D_r^2+(v-z)^2\le e^2,\qquad D_0\le D+D_r.
$$
Indeed, for any two real vectors $u,w$ the squared half trace norm of $uu^T-ww^T$ is $`((\|u\|^2+\|w\|^2)/2)^2-\langle u,w\rangle^2`$, by the two eigenvalues on their span. Tracing out a subsystem can only decrease this distance by restricting the allowed measurements. The memory differences add because the row and remainder are orthogonal on $AB$.

For every $v'$ on the segment from $z$ to $v$, the Euclidean triangle inequality now gives

```math
1-e\le\|(D+D_r,z)\|_2
\le\|(D,v')\|_2+\|(D_r,z-v')\|_2
\le\sqrt{D^2+(v')^2}+e.
```

Consequently $|v'|\ge G$. When $G>0$ neither segment can cross zero, so both endpoints $m,l$ have the sign of $z$. This also proves the claimed calibration.

## Why the bound is exact

For $0\le e<1/2$ choose unit memory vectors $a,b$ with overlap $c\in[0,1]$. Set
$$
x=\sqrt{1-e}|00\rangle a+\sqrt e|01\rangle b,\qquad
y=\sqrt{1-e}|11\rangle b+\sqrt e|10\rangle a.
$$
Here $t_\pm=\pm(1-2e)c$, $l=c$. The difference $\rho_+-\rho_-$ has zero diagonal blocks in the first bit and upper off-diagonal block

```math
K=\begin{pmatrix}\sqrt{e(1-e)}&(1-e)c\\ec&\sqrt{e(1-e)}\end{pmatrix}.
```

Read out its sign on $AB$. The squared bias is $`\|K\|_1^2=\mathrm{Tr}(KK^T)+2|\det K|=4e(1-e)+(1-2e)^2c^2`$. Varying $c$ covers every bias from $2\sqrt{e(1-e)}$ to one. For smaller biases take $c=0$ and apply a random input $Z$ flip to scale the difference down, leaving the classical tests unchanged.

For $e\ge1/2$ use $x=\alpha|00\rangle+\beta|10\rangle$, $y=\alpha|10\rangle-\beta|00\rangle$ with $\alpha=\sqrt{2(1-e)}$, $\beta=\sqrt{2e-1}$. This is an isometry with fixed second record, so both reference correlations vanish. Input phase randomization again yields every $d$.

Access to the discarded memory invalidates the bound. At $e=c=0$ in the first construction the two reduced sign outputs coincide, yet the full isometry can be inverted on its range. The reality assumption is also essential. The complex isometry $0\mapsto00$, $`1\mapsto i\,11`$ gives $e=0,d=1$ and $t_\pm=0$.

## When the input has to be plus

Let $t=t_+$ and $\ell=(1+|t|)/2$. Two valid estimates are

```math
|t|\ge [G-\sqrt{1-[1-2e]_+^2}]_+,\qquad
4(1-e)\le(1+\sqrt\ell)^2+2\sqrt{(1-t^2)(1-d^2)}.
```

The second estimate is sharp at $d=1$. No optimality is asserted for the fixed-input estimates at intermediate $d$. Both also hold for a fixed minus input by precomposing with $Z$.

For the first, $(t_++t_-)/2$ is the mean of $W$ on the average classical output. In the flagged state used above, $Z_{\rm flag}\otimes Z_A$ has mean at least $1-2e$ because every correct codeword gives $+1$. This observable anticommutes with $W$ on the output. The same sum-of-squares argument bounds the magnitude of the average by $`\sqrt{1-[1-2e]_+^2}`$.

For the second, write $F=(x+y)/\sqrt2$, $H=(x-y)/\sqrt2$ as matrices with memory columns $F_i,H_i$. Put $f=(00+11)/\sqrt2$, $g=(00-11)/\sqrt2$, $N=fg^T+gf^T$ and $\Pi=N^2$. Direct expansion gives
$$
4(1-e)=\langle F,\Pi F\rangle+\langle H,\Pi H\rangle+2\langle H,NF\rangle
$$
in the matrix inner product. Select an orthonormal memory basis in which $F^T(W-tI)F$ has zero diagonal. This symmetric matrix is traceless, so a unit vector with zero quadratic form exists between its extreme eigenvectors. Compressing to the orthogonal complement and repeating proves the claim.

Each nonzero column $F_i$ then has unit direction $\xi_i$ with $W$ mean $t$. Write $p=|\langle f,\xi_i\rangle|^2$, $q=|\langle g,\xi_i\rangle|^2$. Because $f,g$ have opposite $W$ signs, each is at most $\ell$. The squared norm of $N\xi_i$ perpendicular to $\xi_i$ is

```math
p+q-4pq\le\min\{p+q,\ \ell-(4\ell-1)(p+q-\ell)\},
```

using $(\ell-p)(\ell-q)\ge0$. Average with weights $`\|F_i\|^2`$. For $u=\langle F,\Pi F\rangle$, Cauchy–Schwarz bounds the perpendicular contribution to $\langle H,NF\rangle$ by $`\sqrt{\min\{u,\ell-(4\ell-1)(u-\ell)\}}`$.

The parallel coefficient $|\langle\xi_i,N\xi_i\rangle|$ is at most $\sqrt{1-t^2}$ because $N$ and $W$ anticommute. Thus the parallel contribution has magnitude at most $\sqrt{1-t^2}\sum_i|\langle F_i,H_i\rangle|$. To bound the sum, let $\delta_i$ be half the trace norm of $F_iF_i^T-H_iH_i^T$. The vector $(\delta_i,|\langle F_i,H_i\rangle|)$ has length $`(\|F_i\|^2+\|H_i\|^2)/2`$ by the two-vector identity above. These lengths sum to one, and $\sum_i\delta_i\ge d$ by the trace norm triangle inequality and recovery contraction. The Euclidean triangle inequality gives $\sum_i|\langle F_i,H_i\rangle|\le\sqrt{1-d^2}$.

Finally $\langle H,\Pi H\rangle\le1$. The function $`u+1+2\sqrt{\min\{u,\ell-(4\ell-1)(u-\ell)\}}`$ increases up to $u=\ell$ and decreases thereafter on its domain, since $4\ell-1\ge\sqrt\ell$. Its maximum gives the stated bound.

For equality at $d=1$, take the isometry

```math
+\ \mapsto\ \sqrt\ell\,f+\sqrt{1-\ell}\,(01+10)/\sqrt2,\qquad
-\ \mapsto\ g.
```

It has $t_+=2\ell-1$, $t_-=-1$, $4(1-e)=(1+\sqrt\ell)^2$. Thus with perfect readback the smallest copy error permitting $t_+=0$ is $1-(1+1/\sqrt2)^2/4\approx0.271446609$. At this threshold the plus output is the product $|++\rangle$, while the corrected mixture still has strength $1/2$. Every larger error with $t_+=0$ is possible as well. Continuously rotate both outputs by local real rotations until the plus image is $|01\rangle$. Then rotate the minus image within its orthogonal complement to $|10\rangle$. Throughout, the plus image is a product and the map remains an isometry. The final error is one, so continuity covers the entire interval.

These are finite real matrix arguments and synthetic checks. There is no claim of priority, experimental confirmation or derivation of the channel model.
