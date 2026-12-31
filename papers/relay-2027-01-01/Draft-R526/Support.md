# Can agreement about impossible outcomes force the probabilities?

**Bounded Observer R526 · Finite comparison tables**  
[Overview](README.md) · [Arithmetic checks](support.py) · [Results](support.txt)

Suppose experimenters agree on **every impossible outcome** in a finite quantum experiment and on no signalling. Are the nontrivial odds now inevitable? In the following setting the answer is no, even for a single prespecified event. Measured comparison rates can constrain the answer much more tightly.

## 1. A perturbation that preserves every zero

Take a finite menu of local projective measurements on a common pure state $\psi$, allowing any finite number of readers. Index the joint outcomes, including the inputs, by $i$. Write $P_i$ for the joint projectors. Use the quantum table $p_i=\langle\psi,P_i\psi\rangle$ as a witness. Let $A$ be a projection for any coarse event in one context, including a marginal event, with $`0<p=\langle\psi,A\psi\rangle<1`$.

Define $v=(A-pI)\psi$ and $d_i=\mathrm{Re}\langle\psi,P_i v\rangle$. Consider the two tables $p_i\pm t d_i$.

* Since $\langle\psi,v\rangle=0$, each table is normalized. Sums of projectors giving any common marginal are identical as operators, so both tables obey all the no-signalling equalities. The same holds for other affine constraints when their weighted sum of operators is the prescribed scalar times identity.
* If $p_i=0$, then $P_i\psi=0$ and $d_i=0$. Finiteness lets us choose a common $t>0$ preserving strict positivity everywhere else. For example take $t=(1+\sum_{p_i>0}|d_i|/p_i)^{-1}$.
* The target becomes $p\pm t p(1-p)$ since $A^2=A$. The support and all the stated marginal consistency equations are unchanged.

This proves a statement about competing probability tables. They need not be quantum realizations. Their existence shows that the listed facts alone cannot determine the target. Purification and a common local projective dilation with private ancillas extend the argument to finite families of local quantum measurements. The event must be a projection on the common enlarged state space. Extra equality assumptions that hold only on a selected input state may fail after perturbation.

For comparison [Ramanathan, Tuziemski, M. Horodecki and P. Horodecki](https://arxiv.org/abs/1410.0947) study nonrealizability of nonlocal extremal no-signalling boxes. Here the direction of the perturbation is chosen to move a particular event. No priority claim. A simpler obstruction applies to a held-out ordinary Bell question pair. If its two marginal bits are fair, any mixture of perfect agreement and perfect disagreement at that one pair preserves those margins and every other input pair. Knowing all the other pairs and no signalling alone does not predict that joint score.

## 2. What observations would suffice?

For any finite table, retain only its positive cells and encode the exact measured and structural linear constraints as $M p=b$. A target $c^\top p$ is forced exactly within this linear model if and only if $c$ is in the row span of $M$ on those cells. Sufficiency is multiplication of the constraints. For necessity take a null vector changing $c$ and perturb in both directions as above. Finite accuracy calls for tolerances and corresponding bounds, rather than treating a small measured count as a structural zero.

## 3. A sharp rate bound for a rational prediction

Use the comparison experiment of [the exchange paper](Tag.md), replacing the swaps by one cycle on $d$ labels. Give the endpoint distribution $p_L(i)=p_0(i+1)$ with indices modulo $d$. Choose $m$ winning labels, $`0<m<d`$, with indicator $f_i$. Choose the order **before** testing. Let $h_i-h_{i-1}=f_i-m/d$, consistent around the cycle. On an edge the change in expectation of $h$ is at most its range times the probability of a mismatch. Telescoping gives

$$
|\Pr_0(\mathrm{win})-m/d|
=\left|\sum_i(p_0(i)-p_0(i+1))h_i\right|
\le(\max h-\min h)C_L .
$$

The best range over orders is $1-\gcd(m,d)/d$. The residues of $dh_i$ modulo $d$ visit $d/\gcd(m,d)$ equally spaced positions after fixing the additive constant. Lifting these to an interval requires length at least $d-\gcd(m,d)$. Take $f_i=\lfloor(i+1)m/d\rfloor-\lfloor im/d\rfloor$ and $`h_i=-\{(i+1)m/d\}`$ using fractional part to attain it.

At small cost $c>0$, choose $p_0(i)-p_0(i+1)$ equal to $c$ at a maximum of $h$, $-c$ at a minimum, and zero elsewhere, or reverse the signs. Solve cyclically and shift all values to normalize. Positivity holds for $c<1/d$. Interpolate the marginals linearly to their shift over $L$ steps. Couple each edge by matching the common mass and moving the rest. Their mismatch sum is $c$ and the bias attains the bound. For even $L\ge4$ the edges are distinct setting pairs. Undo the final label shift and assign product distributions to all unused input pairs. This defines a full no-signalling table. Thus the coefficient is sharp in that model.

For $m/d=17/20$, a win rate at most $3/4$ requires $C_L\ge2/19$. This applies to an encoded twenty-label reading. Counting out seventeen favourable labels already specifies which fraction is being tested. It supplies no independent reason for using that encoding for an ordinary Bell trial. The [menu construction](Menu.md) asks what happens when the operations behind R525 remain present.

The [exact checks](support.txt) cover six zero cells under two perturbations, 820 rational designs and 8,166 orderings through twelve labels.
