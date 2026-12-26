# One bit, varied supply, full probability spectrum

**R221 · Exact finite supplement to the tag test**

[Guide](README.md) · [Tag experiment](Tags.md) · [Shared implementation](Shared.md) · [Calculations](spectrum.py)

The [bounds in (2)](Tags.md) can be sharpened to an identity. Treat each signal as an independent letter $i$ of probability $p_i=q_i/n$, blank otherwise. The exact certification probability $C_m$ is the probability of seeing the ordered subsequence $n,n-1,\ldots,1$ in $m$ draws. No one needs to measure the unknown eigenbasis. This is a calculation of the probability for either quantum implementation. The connection between permutation measurements and random words is familiar from spectrum testing. [O'Donnell and Wright](https://arxiv.org/abs/1501.05028) Here a direct proof in a single fixed multiplicity sector suffices.

## 1 · Why the two spaces are exactly the same

Work on the lost positions, with any fixed multiplicity of each eigenlabel. By [Tags section 3](Tags.md) the dimension orthogonal to all alternating ranges is at most the number of words avoiding the decreasing subsequence of length $n$. We prove the reverse inequality already for the smaller space spanned by tensors in proper hyperplanes of colour space.

For any avoiding word, assign each position to the class given by the length of the longest strictly decreasing subsequence ending there. There are at most $n-1$ classes. Within any class the letters are nondecreasing, since a smaller later letter could extend the earlier decreasing subsequence.

Take a formal vector $v_j$ with independent coordinates for each class $j$. Form the pure tensor using $v_j$ at every position of class $j$. Each evaluation is contained in the tensor power of a common hyperplane because at most $n-1$ vectors are used. Extract the coefficient of the monomial that specifies the number of each letter within each class of our word. This vector remains in the same **span over all hyperplanes**, by polynomial interpolation in finitely many variables. It is the sum of all words with the prescribed per-class multiplicities. Its lexicographically smallest word is precisely the original avoiding word, with coefficient one.

There is such a vector for every avoiding word, and their different smallest words imply linear independence. This proves the reverse dimension bound. The hyperplane span lies in the orthogonal complement of the alternating ranges, so the spaces coincide. For zero lost positions take the empty word as a failure. For $n=1$ any nonempty lost set certifies immediately. Consequently the two projectors in [Tags](Tags.md) and [Shared](Shared.md), on corresponding colour slots, give exactly the same probability. Weighting by the probabilities of each multiplicity and then averaging over the set of losses proves the identity.

## 2 · Waiting-time law

Let $Y$ be the number of draws required. Before a successful letter the next draw has the same distribution as the first. Thus $Y$ is a sum of independent geometric waiting times of parameters $p_i$, counting each success. For positive parameters,

$$
 E Y=\sum_i 1/p_i,\qquad
 E z^Y=\frac{(\prod_i p_i)z^n}{\prod_i[1-(1-p_i)z]},
 \qquad C_m=\Pr(Y\le m). \tag{11}
$$

Equivalently a small stochastic matrix with states $0,\ldots,n$ advances from $j$ to $j+1$ with probability $p_{n-j}$ and otherwise stays, with $n$ absorbing. Its $`m`$th power gives the probability even when some parameters coincide. This matrix computes an ensemble weight. It is not an assertion of a classical monitored trajectory inside the unitary detector.

## 3 · An inverse with exactly $n$ probabilities

At a common age use independently prepared batches of sizes $m=n,\ldots,2n-1$ and suppose their **population** probabilities $C_m$ are known. These are the instantaneous flags under the bare or exactly dressed response. The later clocked memories do not satisfy this formula without a correction for their transfer dynamics.

If $C_n=0$, at least one direction is absent and the entire curve is zero. No other eigenvalue is then determined by this test. Otherwise $C_n=\prod p_i$. Put $C_{n-1}=0$ and

```math
 h_j=(C_{n+j}-C_{n+j-1})/C_n,\quad 0\le j<n.
```

The $h_j$ are the first coefficients of the reciprocal of $D(z)=\prod_i[1-(1-p_i)z]$. Set $d_0=1$ and recursively $d_j=-\sum_{k=1}^j h_k d_{j-k}$ for $`1\le j<n`$. The missing final coefficient is $d_n=C_n-\sum_{j=0}^{n-1}d_j$ since $D(1)=C_n$. Then the monic polynomial $x^n D(1/x)$ has roots $1-p_i$ with multiplicity. Thus $q_i=n p_i$ are determined up to permutation, including ties.

This inverse gets small differences from rare events. At a single contact $C_n=\det Q/n^n$ is of order $t^{2n^2}$. Even estimating it to fixed relative accuracy by direct sampling can take order $1/C_n$ independent trials. The subsequent subtraction and root finding can magnify noise. The inverse establishes identifiability with exact populations, not practical estimation at arbitrarily short times. It also cannot identify an absolute time unit or a hidden basis.
