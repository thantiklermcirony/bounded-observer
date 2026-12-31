# Why reverse two loops together?

**Daniel John Murray · Bounded Observer R547 · 1 January 2027 · Written mathematics for review**

[Exact checks](blind.py) · [Transcript](blind.txt) · [Formal theorem](Archive.lean)

An apparatus can pass every comparison between two piles of journeys. It can also pass the randomized reversal test on every single loop, even when that loop sits beside an arbitrary collection of others. A shared setting that changes between launches can still defeat the representation by a single trace model. **Two loops reversed by the same coin expose it.**

The example below uses a two-level system. It achieves the largest possible discrepancy for two pairs of unitary loops under the stated symmetry. A four-level example also agrees with a single model on every record of up to three loops. These are mathematical examples and prospective tests. The arguments in this note are separate from the Lean proof of `two_piles`.

## 1. The rules under test

Let $S(X)$ be a real score on finite multisets of loops, called bags. Write addition for pooling and $\bar X$ for applying star to every loop. We require $S(\varnothing)=1$. The single-loop rule is

```math
\tfrac12[S(X+\{g\})+S(X+\{g^*\})]=S(X)S(\{g\})
```

for every $X,g$. The two-loop rule replaces $`\{g\}`$ by $Y$ of size two and $`\{g^*\}`$ by $\bar Y$. Both entries turn around together.

For a fixed number of travellers, let $K_{ij}$ be the score on the bag of cycle words obtained by comparing journeys $i,j$ as in the formal theorem. The preference rule requires $c^T K c\ge0$ for the difference $c$ of two nonnegative piles of equal total mass. These are precisely the real vectors of sum zero. In a trace model $T$ the score is $`\mathrm{Re}\,\prod_{g\in X}\mathrm{Tr}\,T(g)`$, counting multiplicities. Each such model satisfies preference and every reversal rule by the matrix direction of the theorem.

Put $`d=S(\{1\})`$. An idle loop multiplies the score by $d$. For $d>0$ write $r(X)=S(X)/d^{|X|}$ and measure the discrepancy

$$
 V(X,Y)=\tfrac12[r(X+Y)+r(X+\bar Y)]-r(X)r(Y).
$$

Normalization is for the reversal experiment. Apply preference to the **original** scores, since two journey pairs with the same traveller count can give different numbers of cycles.

## 2. A switch that passes every single-loop test

Take the cyclic group of order four with generator $g$ and star given by inversion. On each launch choose equally between

$$
 T_+(g)=iI_2,\qquad T_0(g)=\mathrm{diag}(i,-i).
$$

Keep the choice for the whole bag. Average the two scores. Preference holds at every order by linearity in $S$. Whole-bag reversal preserves the score. Both models have the same real trace on each group element, so the right side of every single-loop rule is linear in the mixture too. This proves passage of all the stated tests without enumerating journeys.

Let $`Y=\{g,g\}`$. The normalized scores are

| Source | $r(Y)$ | $r(Y+Y)$ | $r(Y+\bar Y)$ |
|---|---:|---:|---:|
| $T_+$ | $-1$ | $1$ | $1$ |
| $T_0$ | $0$ | $0$ | $0$ |
| Equal mixture | $-1/2$ | $1/2$ | $1/2$ |

Thus $V(Y,Y)=1/2-1/4=1/4$. The unnormalized gap is $4$. No single trace model of **any** size has this score table. In general, for a shared random choice of trace models of the same dimension, $V(X,Y)$ is exactly the covariance of the two conditional real normalized scores. Independently flipping each loop would instead give $r(X)\prod_{g\in Y}s_g$ with $`s_g=r(\{g\})`$. In this example both joint settings give the same mean. The contrast tests sharing a setting within a launch against redrawing it between launches. A correlated quantum implementation remains possible.

Even three loop labels suffice. Take the cyclic group of order three and replace $i,-i$ by the two nontrivial cube roots of unity. The three entries in the mixture row become $-1/8,-7/32,17/32$, giving gap $9/64$. With fewer than three elements star must fix every element since it fixes the identity. Then the single-loop rule already gives full multiplicativity.

### A rival matching every shorter record

Use order four again. In dimension four choose $iI_4$ with probability $1/4$ and two copies each of $i,-i$ on the diagonal otherwise. Compare with the fixed diagonal having three copies of $i$ and one of $-i$. The normalized trace of an odd power is $\pm i t$, with $t=1,0$ in the two branches and $t=1/2$ in the fixed device. Even powers are scalar signs. Through three loops the real score involves only $1$ and $t^2$. The two sources agree because both give mean square $1/4$. At four copies of $g$ the scores are $1/4$ and $1/16$. This also gives $V(Y,Y)=3/16$ for the mixture.

## 3. What is minimal?

Suppose **whole-bag reversal symmetry** $S(\bar X)=S(X)$ holds. The single-loop rule then also settles every case with $|X|\le1$ by exchanging the arguments. The first possible failure uses two loops against two.

The smallest total permitting failure is $d=2$. Compare the two idle permutations at order two with coefficients $+1,-1$. Preference gives $2d(d-1)\ge0$. At order three use all six idle permutations with their signs as coefficients. Each row in the signed sum contributes $d^3-3d^2+2d$, so $6d(d-1)(d-2)\ge0$. Below two only $0,1$ survive.

For either remaining value, at any positive order every two idle permutations have identical scores against one another and themselves. Their difference has zero quadratic value. In the symmetric form it is therefore orthogonal to every zero-sum vector, by testing all real multiples in a linear combination. Subtracting an idle journey from any journey shows that the two idle rows agree everywhere. Compare a labelled tuple against the idle identity and then against an idle full cycle. The first gives its bag score, the second the score of a single concatenated word. We can arrange the cycle and labels in any desired order. For two nonempty bags concatenate each to one word, choosing the reversed order for the second bag after star. The single-loop rule on these words gives the full rule. Empty bags follow by symmetry.

### Why the symmetry qualification matters

Preference alone ignores every term odd under simultaneous reversal, since swapping the two journeys reverses the bag. On order four write $r_o$ for the number of odd exponents in a bag and $\eta$ for the product of signs $+,+,-,-$ assigned to exponents $0,1,2,3$. In total one set

$$
 S(X)=\eta\big[\cos(\pi r_o/2)+\mathbf1_{r_o=3}\big].
$$

The cosine term is the genuine scalar model $g\mapsto i$. The correction reverses sign globally. Odd singleton additions cancel when averaged, and even additions multiply by their scalar sign. Every score remains between $-1$ and $1$. The two-loop rule fails by one for $`X=\{g\},Y=\{g,g\}`$, although every two-loop self-comparison $X=Y$ passes. Multiplying by $d^{|X|}$ for any positive integer $d$ gives the same obstruction with a scalar action on $d$ levels.

Even total zero is possible algebraically without symmetry. On order three give the empty bag score one, all nonempty bags zero except size three, and on triples take the product of the values $0,1,-1$ assigned to $1,g,g^2$. Again the change is odd, and adding a singleton and its reverse gives cancelling corrections. There is no normalized zero-dimensional experiment here.

## 4. A smaller family of checks

Assume whole-bag reversal symmetry, preference at every order and the single-loop rule. **It suffices to test $S(Y+Y)+S(Y+\bar Y)=2 S(Y)^2$ for each pair $Y$**, with no arbitrary first bag in the extra tests. The cases $d<2$ were settled above. For $d\ge2$ the key is that $V$ is positive semidefinite.

First append two idle travellers to every journey, making one copy with the markers fixed and another with them exchanged. Give the copies opposite coefficients. Their joint coefficients sum to zero. The four blocks give the original quadratic form multiplied by $2(d^2-d)>0$, since matching markers add two idle loops and unlike markers add one. Hence preference implies unrestricted real positivity in each order.

Next, the following two kernels are positive semidefinite on arbitrary finite lists:

```math
 H(A,B)=r(\bar A+B),\qquad
 H'((A,g),(B,h))=r(\bar A+B+\{g^*h\}).
```

To see this, make $m$ replicas of each list entry. Give each replica its own disjoint slots carrying its bag, with identities in every other slot. Use the identity permutation throughout. For $H'$ also give every replica one common slot carrying its own label. Divide the whole comparison matrix by $d^k$ for its common traveller count $k$. Every off-diagonal entry is now exactly the desired kernel entry by removal of idle loops. A replica compared to itself may differ, but its normalized value is independent of $m$. Divide each list coefficient equally among its replicas. The diagonal correction to the quadratic form decays as $1/m$, proving positivity in the limit. This proof uses arbitrarily many travellers.

Use formal vectors $[A]$ with Gram matrix $H$ and $e=[\varnothing]$. Then $V$ is the Gram matrix of

$$
 \tfrac12([A]+[\bar A])-r(A)e.
$$

This follows by expansion and whole-bag symmetry. Consequently $|V(X,Y)|^2\le V(X,X)V(Y,Y)$. If every pair has zero diagonal discrepancy then every two-loop rule follows, and the short-rule extension in the formal theorem finishes the argument. If $|r|\le1$ everywhere, diagonal discrepancies at most $\epsilon$ on the pairs bound every two-loop discrepancy by $\sqrt\epsilon$. This concerns exact scores. Agreement in a finite sample cannot establish all the premises.

## 5. The quarter gap is sharp

Continue with those hypotheses. For $`Y=\{g,h\}`$ of unitary loops, meaning $`g^*g=gg^*=h^*h=hh^*=1`$, write $`s_j=r(\{j\})`$,

$$
 m=(s_gs_h+s_{gh})/2,\qquad R=1/2-(s_g^2+s_h^2)/4 .
$$

Then

$$
 V(Y,Y)+(r(Y)-m)^2\le R^2.
$$

Thus $|V(X,Y)|\le1/4$ for **any two pairs** of unitary loops. The equal mixture attains the bound. No assumption that the score is itself a mixture enters this upper bound.

Here is a proof on finite real linear combinations of formal vectors. Write $`L_j[A]=[A+\{j\}]`$. In the form $H$ we have $`\langle v,L_jw\rangle=\langle L_{j^*}v,w\rangle`$. The shifts commute, and the singleton rule gives $`\langle v,L_jv\rangle=s_j\|v\|^2`$. Put $`B=(L_gL_h+L_{g^*}L_{h^*})/2`$, a symmetric operator in this form. Set $`u=L_{g^*}v,w=L_hv`$. Then $\langle u,w\rangle=\langle v,Bv\rangle$. Apply $`2|\langle p,q\rangle|\le\|p\|^2+\|q\|^2`$ to $u-s_gv,w-s_hv$ to get

```math
 2|\langle v,Bv\rangle-s_gs_h\|v\|^2|
 \le\|u\|^2+\|w\|^2-(s_g^2+s_h^2)\|v\|^2 .
```

In $H'$ let $J_j[A]=[(A,j)]$ and $J=J_1$. For unitary $j$, $J_j$ preserves norms. Also $\langle Jv,J_jw\rangle'=\langle v,L_jw\rangle$. The inner product of $`J_{g^*}v`$ with $J_hv$ equals $`s_{gh}\|v\|^2`$ by the singleton rule applied to $gh$ and symmetry of the quadratic sum. Apply the same bound to $`J_{g^*}v-Ju,J_hv-Jw`$ to obtain

```math
 2|\langle v,Bv\rangle-s_{gh}\|v\|^2|
 \le 2\|v\|^2-\|u\|^2-\|w\|^2 .
```

Adding gives $`|\langle v,(B-mI)v\rangle|\le R\|v\|^2`$. For $z=(B-mI)e$ of positive norm, subtract the quadratic forms at $`e\pm z/\|z\|`$ and use the bound on each to get $`4\|z\|\le4R`$. The zero-norm case is immediate. Expanding $`\|z\|^2`$ proves the claim.

## 6. A prospective sign experiment

For the order-four examples assume maximally mixed targets and a phase-calibrated controlled operation. Compare identity with the tensor product of the requested loop operations on separate targets. A control prepared in $|+\rangle$ and read in the $X$ basis gives a sign with mean $r(X)$ by the normalized trace formula. The phase of $iI$ matters. An uncontrolled use cannot distinguish that phase.

Use a fair coin on each trial.

* On one branch launch a single four-loop comparison, with an independent fair coin choosing $Y+Y$ or $Y+\bar Y$. Count success for a positive sign.
* On the other branch launch **two independent** comparisons of $Y$. Count success for a negative product of their signs.

The success probability is $1/2+V(Y,Y)/4$. A fixed trace model gives exactly half. The two-level mixture gives $9/16$ and the four-level mixture gives $35/64$. The hidden setting is shared within each launch and redrawn independently between launches. A setting that persists through both nominally independent launches can defeat the contrast.

Choose one design before collecting data. Count all trials, scoring missing readouts as failures. The allowance is a separately justified absolute bound on the whole randomized success probability conditional on all earlier records. Include erasures and control errors in it.

| Alternative | Allowance | Reject at or above | False rejection below | Power above |
|---|---:|---:|---:|---:|
| Two levels | 0 | 425 of 800 | 0.04157 | 0.9651 |
| Two levels | 0.01 | 850 of 1,600 | 0.04690 | 0.9584 |
| Four levels | 0.01 | 2,095 of 4,000 | 0.04235 | 0.9535 |

For allowance $b$, evaluate the binomial upper tail at $1/2+b$ for size and $1/2+V(Y,Y)/4-b$ for power. Realizing conditional successes by independent uniform numbers below the current conditional probability gives the upper and lower comparisons even under bounded drift. A rejection challenges the pooled-score rule and experimental assumptions together. It does not identify the hidden mechanism or challenge quantum mechanics.

Run **python -B blind.py** with Python 3.11 and assertions enabled. The checks use rational arithmetic for the examples, actual permutation bags, small Gram matrices, the quadratic inequalities and all three tails. They do not establish the general proofs by enumeration.
