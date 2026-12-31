# Two partners suffice for the original score

**R529 · Candidate proof, independent review needed**  
[Checks](four.py) · [Results](four.txt)

Keep the six-site scoring rule but use two left and two right sites. At zero average the same chained score across the four possible partners. At one use the two matched pairs. The four-site version still forces perfectly readable local records at the maximum. Its near-maximum bound below is uniform in dimension and extremely conservative. The [alternative game](Two.md) gets a better rate and smaller test with a different branch-zero rule.

## 1. The first branch is capped at four

Fix one right laboratory with reflection observables $M_i$ and let the two left sites use $A_i,C_i$. Use cyclic indices and put

$$
D_i=M_i-M_{i+1},\quad L=\tfrac12\sum_i (A_i+C_i)D_i,\quad H=4I-L .
$$

Then $0\le H\le10I$. Indeed, take any two edges with $A$ and the third with $C$. Condition on the latter site's answer to the latter question, a fixed sign. The remaining five vertices form a path between opposite constants after relabelling signs. The sum of the six probabilities of disagreement is at least one by the triangle inequality on one-site sign probabilities. All marginal comparisons are valid conditionally on that fixed third-site outcome. Thus the sum is at most four. Swap $A,C$ and average. The argument applies to every state and therefore gives an operator inequality. This is the usual chained monogamy mechanism, related to [Ramanathan and Horodecki](https://arxiv.org/abs/1402.4453).

## 2. An exact trine cannot saturate this cap

Replace the tested right observables by the Pauli trine $m_1=z$, $m_{2,3}=(-z\pm\sqrt3 x)/2$ on a qubit. Use a star on $L,H$ for this substitution, keeping arbitrary left sites. Write $m_i-m_{i+1}=\sqrt3(u_i x+v_i z)$ for scalar trine coordinates $u_i,v_i$. Put $U=\sum u_i A_i$, $V=\sum v_i A_i$ with primed versions from $C_i$. Then

$$
U^2+V^2=\tfrac92 I-\tfrac12(\sum A_i)^2\le\tfrac92 I .
$$

Likewise for the primed pair. The two terms of $xU+zV'$ anticommute because the left sites commute. So do those of $xU'+zV$. The sum of their two squared operators is at most $9I$. Thus $`\|L_*\|\le3\sqrt{3/2}`$ by Cauchy–Schwarz on the two lengths and the prefactor $\sqrt3/2$. Consequently $`H_*\ge cI`$ for $c=4-3\sqrt{3/2}>0$. This gap is the key ingredient.

## 3. Transfer the inverse into the actual laboratory

Let $\psi$ purify the matched branch-one state on the chosen right lab and its remote systems. Write $r=\sqrt3$, $\delta=\sqrt{2r d_1}$ for the branch-one deficit $d_1=3r-Y_1$ of the chosen pair. Use common local dilations throughout. Put
$$
S=\sum M_i,\qquad Z=M_1,\qquad X=(M_2-M_3)/r.
$$
Both versions of the chained sum of squares, grouping by each side in turn, give

```math
\|S\psi\|\le\delta,\qquad
\|(D_i-r A_i)\psi\|\le\delta,\qquad
\|(r M_i-(A_i-A_{i-1}))\psi\|\le\delta ,
```

where $A$ is the matching partner. Every letter among $M_i,Z,X$ thus has a remote substitute with error at most $\delta/r$. Use $A_2$ for $X$. The operators and substitutes have norm at most $h=2/r$. For any word $F$ of length $k\le2$ in those letters,

```math
\|S F\psi\|\le [h^k+(3/r)k h^{k-1}]\delta\le6\delta.
```

Indeed replace factors from the right, commuting their remote substitutes to the left, at cumulative cost $k h^{k-1}\delta/r$ before applying $S$. For $k=0,1$ the respective bounds are $\delta,3\delta$.

Define the linear substitution $\mathcal U$ on the qubit basis $1,z,x,zx$ by replacing $z,x$ by $Z,X$ in that order. It acts identically on external coefficient matrices. This substitution need not be multiplicative. However
$$
3(X^2-I)=ZS-S(M_2+M_3),\qquad XZ+ZX=XS+SX .
$$
It follows that $`\|(X^2-I)\psi\|\le3\delta`$, $`\|(XZ+ZX)\psi\|\le5\delta`$ and $`\|(XZ+ZX)X\psi\|\le10\delta`$. Consequently left multiplication by $x$ before substitution differs on $\psi$ from left multiplication by $X$ afterwards by at most $13\delta$ on each basis element. For $zx$ use $XZX=(XZ+ZX)X-ZX^2$. Left multiplication by $z$ is exact. Since $M_{2,3}=(S-Z\pm rX)/2$, for each basis element $q$,

```math
\|(M_i\mathcal U(q)-\mathcal U(m_i q))\psi\|\le15\delta.
```

Let $v$ purify branch zero, appending enough unused systems to match dimensions. Choose the purification $\psi$ so $|\langle v,\psi\rangle|$ equals the root fidelity of the right marginal states. This is the singular-value maximization over unitaries on the complementary purification space. Remote substitutes for $\psi$ may be conjugated by that unitary. Importantly the displayed right-site bounds stay valid. The external coefficient matrices below use the actual *branch-zero* left observables and only need to commute with the right site.

Expand $`H_*^{-1}=\sum_q q\otimes T_q`$ in the four-element basis. Each coefficient has norm at most $1/c$ by normalized partial trace after multiplying by $`q^*`$. Put $`G=\mathcal U(H_*^{-1})`$. Then $`\|G\|\le5/c`$ and

```math
\|(HG-I)\psi\|
=\|(H\mathcal U(H_*^{-1})-\mathcal U(H_*H_*^{-1}))\psi\|
\le 360\delta/c .
```

There are three differences, two letters per difference, four basis elements and error at most $15\delta$ per term. The order of the external factors is unchanged.

## 4. The record follows

Put $d_0=4-Y_0=\langle v,Hv\rangle$ for this right site's average on branch zero. Then

```math
|\langle v,\psi\rangle|
\le \|Hv\|\|G\|+360\delta/c
\le (5\sqrt{10d_0}+360\sqrt{2r d_1})/c .
```

At the maximum the two conditional right supports are orthogonal. More generally with priors $a,b$, the error $e$ of the optimal local decision obeys $e\le\sqrt{ab}|\langle v,\psi\rangle|$ by the trace estimate in R528. Cauchy–Schwarz gives
$$
e^2\le (250 b+259200r a)(a d_0+b d_1)/c^2 .
$$
The combined deficit for a given site is at most twice the four-site overall deficit, by nonnegativity. Reverse roles and relabel to obtain the same conclusion for each left site. The coefficient gives little practical utility. This proof concerns the exact limit and the exponent.

## 5. Why a better exponent cannot hold uniformly

Use a fair bit. On branch zero, tell the two left readers which of two almost identical right vectors was prepared at the first right lab. For the two possible code states $`v_\pm=\sqrt{1-t}\,q\pm\sqrt t\,u`$ use the simple R528 example with the zero signal, so the first right reader has a deterministic positive response to question one and a deterministic negative response to question two or three. Both left laboratories know which pair to use and therefore both achieve four against it. Let the second right site return $(+,-,-)$ deterministically. Its differences are $(2,0,-2)$, so either left strategy $(+,-,-)$ or $(+,+,-)$ gives four against it too.

On branch one, use the original Bell signal and programme $u$ with probability $t$, else an orthogonal third programme, at the first matched pair. The other matched pair uses a perfect trine. All other readers have prepared branch flags. The deficit of the first pair on branch one is $\sqrt3 t$, hence the total fair deficit is $\sqrt3 t^2/4$. The optimal whole-lab error for the first right reader is $t/4$ by the overlap of the zero-signal sectors. This proves the square-root exponent is necessary. The same example extends to three partners by adding a further copy of the second right and informed left roles.
