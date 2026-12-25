# Counting what the observer can reach with an unknown source

**R166 · A return experiment built from exchange measurements**

[Overview](README.md) · [Lean identities](Source.lean) · [Matrix replay](source.py) · [Transcript](source.txt) · [Checks](Checks.md)

A level may never be reached. Or it may be reached so rarely that a finite record misses it. The distinction matters when a model gives every level the same weight.

**Result.** Given independent repeatable copies of an unknown state, the specified pairwise exchange measurement and a finite alphabet of reversible controls, exact expectations determine the dimension of the smallest reachable invariant space. They give the normalized squared trace of every relative word on that space. Its size, internal divisions and occupation probabilities need not be supplied. A completely inaccessible summand remains undetermined. Even one arbitrarily rare level prevents a uniform finite-copy guarantee for this exact task.

## 1. What is assumed

Work in a finite quantum realization. Each new register starts independently in the same unknown density matrix $\rho$. Each letter is a fixed unitary on such a register. One may choose random words independently, hold a register without uncontrolled relative motion, and measure the exchange $S$ of two whole registers with the Lüders update $M\mapsto P_s M P_s$ in the unnormalized branch of sign $s=\pm1$, where $P_s=(I+sS)/2$. Retain both registers or discard one as directed. Comparing arms at equal times requires matched operation or a known common frame.

These are substantial physical resources. A device that prints the correct sign frequencies but disturbs each sector arbitrarily or destroys both inputs need not work. [A separate test](Bright.md) can use a repeatable measurement with a faithful post-measurement mixture. The algebraic permutations in the One Law do not manufacture this instrument.

## 2. From signs to powers

Multiply the recorded signs and average. Linearity means the signed sum after one reading is

$$
\mathcal J(M)=P_+MP_+-P_-MP_-=(SM+MS)/2.
$$

Discarding the second register gives

```math
\mathrm{Tr}_2\mathcal J(A\otimes B)=(AB+BA)/2 .
```

The two terms follow from $S|i,j\rangle=|j,i\rangle$. With a fresh copy each time and the first register retained, a chain of $k-1$ swaps therefore supplies the **virtual input** $\rho^k$. This means the weighted expectation of every subsequent linear test is its evaluation on $\rho^k$. Each physical branch has its own conditional state. The mean product of the chain signs alone is $`m_k=\mathrm{Tr}\,\rho^k`$.

For two independent chains, retain both outputs, measure their swap, apply $U$ and $V$ on the two arms, and measure swap again. Count both new signs along with the chain signs. With $W=V^\dagger U$, the mean for Hermitian virtual inputs $A,B$ is

$$
\mathrm{Tr}\big[S(U\otimes V)\mathcal J(A\otimes B)(U\otimes V)^\dagger\big]
=\mathrm{Re}\big(\mathrm{Tr}(AW)\overline{\mathrm{Tr}(BW)}\big).
$$

Use $S(U\otimes V)S=V\otimes U$, then factor the two traces. The adjoint in $W$ requires no backward motion on either arm. Identical ordinary inputs give $|\mathrm{Tr}(\rho W)|^2$. [Source.lean](Source.lean) clears the factors of two in these identities.

## 3. When to stop adding words

For a source $\sigma$ use its chain moments and compute $e_0=1$ and

$$
k e_k=\sum_{j=1}^k(-1)^{j-1} e_{k-j} m_j .
$$

These are the elementary symmetric functions of the eigenvalues. Compare coefficients in the logarithmic derivative of $\prod_i(1+t\lambda_i)$. Positivity makes the first zero $e_{r+1}$, where $r$ is the rank. These numbers are precisely the weights of the antisymmetric sectors on $k$ independent copies. In an eigenbasis each strictly increasing list contributes its product of eigenvalues once. No collective measurement of that sector was used.

Starting with $\sigma_0=\rho$, prepare

$$
\sigma_{k+1}=\frac{\sigma_k+\sum_{a=1}^l U_a\sigma_k U_a^\dagger}{l+1}.
$$

Choose the identity or one of the $l$ letters uniformly at each step, independently for every copy. The support is the span of the old support and all its images, by positivity. **Stop the first time the rank stays the same.** Nested spaces of equal finite dimension coincide. Each unitary maps this space onto itself, so the inverse does too. Every invariant space containing the original support contains each iterate. The first plateau therefore gives exactly the smallest such space $E$. There are at most $`D-\mathrm{rank}\,\rho`$ strict increases in ambient dimension $D$.

For finitely many time-independent generators, two positive durations of irrational ratio per generator suffice in the exact model. The support then reduces the two unitaries and their inverses. The integer combinations of durations are dense, so continuity gives invariance for the entire flow. This extension assumes the durations can actually be specified.

### A shortcut when only the binary tests matter

There is no need to locate the plateau to use [the bright tests](Bright.md). Choose a random word of length $h$ with probability $2^{-h-1}$ for the length, then draw each letter uniformly from the alphabet including identity. Use independent draws on the two registers. Every finite word occurs with positive probability and the mean length is one. The resulting state $\bar\sigma=\sum_{h\ge0}2^{-h-1}\sigma_h$ has support exactly $E$. Indeed its kernel is the intersection of the kernels of the positive summands. Two such inputs and a Lüders exchange leave $\Omega=\bar\sigma\otimes\bar\sigma$ unchanged on average and positive definite on $E\otimes E$.

Thus the exact bright tests apply **on the reachable space with an arbitrary independent source**, without knowing its rank or balancing its eigenvalues. The operation count is finite almost surely with no fixed upper bound. No finite run establishes faithfulness from the data. A word that reaches a rare direction can have arbitrarily small sampling probability. The shortcut yields dimension constraints from exact expectations. Obtaining the uniform readings or counting the rank requires more work.

## 4. Recovering the missing uniform comparison

For the plateau source, compute the following real combination of chains of lengths $1$ to $r$.

$$
A_r=\frac1{r e_r}\sum_{j=1}^r(-1)^{j-1}e_{r-j}\sigma^j .
$$

The polynomial for $rA_r$ is $1-\prod_{\lambda_i>0}(1-x/\lambda_i)$ at eigenvalue $x$, with multiplicities. It vanishes at zero and equals one on the support. Thus $A_r=P_E/r$. Use it on both arms of Section 2 by combining the measured means with the two corresponding coefficients. At most $r^2$ ordered settings per word pair are needed after calibration. The resulting answer is

```math
\boxed{\left|\frac{\mathrm{Tr}_E(V^\dagger U)}{r}\right|^2}.
```

Only three registers need be simultaneously live during the chains if one can hold the first output while making the second. Signed coefficients may be large. Counting settings says little about the number of trials.

With matched controls and the continuous time access specified there, this identifies both a size and the input needed for [the inverse problem](Visible.md). If [the switch criterion](Calibration.md) then identifies $n$ two-level factors, the reachable multiplicity is **exactly** $r/2^n$. If this equals one, the full-register hypothesis of R165 on this space has passed a separate test. Its specific profiles must still be supplied or synthesized and checked. More generally $r$ must be a multiple of the minimum dimension in [Visible](Visible.md). All these checks concern the same invariant sector. No experiment described here rules out an extra orthogonal space with neither preparation weight nor access through a letter. In the simulation the successive sizes are $1,3,4,4$ inside six levels. A raw return of $0.523328$ becomes $0.5$ on the four reachable levels.

## 5. A finite-precision substitute for a rank claim

For $\rho_\epsilon=\mathrm{diag}(1-\epsilon,\epsilon)$ and the sole toggle $Z=\mathrm{diag}(1,-1)$ the normalized return on the reachable space is one when $\epsilon=0$ and zero for every $0<\epsilon<1$. With $N$ independent inputs the second source gives the first source's entire input with probability $(1-\epsilon)^N$. Thus even an adaptive experiment with at most $N$ inputs has outcome total variation at most $1-(1-\epsilon)^N$. No fixed finite sample size can resolve that jump uniformly.

There is a useful replacement. Fix **any** $k$ with $e_k>0$ without assuming a rank plateau. Use the polynomial in Section 4 with $k$ replacing $r$. In the eigenbasis its entries are

$$
a_i=\frac{\lambda_i e_{k-1}(\lambda_{\ne i})}{k e_k}.
$$

This follows by expanding $e_j=e_j(\lambda_{\ne i})+\lambda_i e_{j-1}(\lambda_{\ne i})$. Each entry is $1/k$ times the inclusion probability for index $i$ in a size-$`k`$ subset weighted by the product of its eigenvalues. Consequently $0\le A_k\le I/k$ and $`\mathrm{Tr}\,A_k=1`$. The ordering follows that of $\lambda$ by comparing subsets containing only one of any two indices.

Let $P$ select the top $k$ eigenvectors, choosing consistently at ties. A final single swap on the two virtual copies measures $`\mathrm{Tr}\,A_k^2`$. It bounds the trace norm distance

```math
\|A_k-P/k\|_1=2(1-\mathrm{Tr}\,PA_k)
\le 2(1-k\mathrm{Tr}\,A_k^2)=:\eta .
```

Indeed $k a_i$ are weights in $[0,1]$ of total $k$. Their weighted sum of the $a_i$ cannot exceed the sum of the largest $k$. For a source with weights $0.6,0.3999,0.0001$ and $k=2$ the bound is $0.00083285$, against actual distance $0.00041656$.

Every squared return differs from the $P/k$ comparison by at most $2\eta$, since both amplitudes have modulus at most one. To check whether a letter stays inside $P$, use one swap after moving one virtual input. The scaled mean $L_a=k\mathrm{Tr}(A_k U_a A_k U_a^\dagger)$ differs from $\mathrm{Tr}(P U_a P U_a^\dagger)/k$ by at most $2\eta$. Replace one factor at a time, using the operator norm bound $1/k$. Set $b_a=\max(0,1-L_a+2\eta)$. Then

```math
\|(I-P)U_a P\|_F^2/k\le b_a.
```

A single family of unitary replacements on this $k$-space works for all words. In a singular value decomposition of $PU_aP$ restricted to $P$, replace all singular values $s_j$ by one, giving $R_a$. The squared distance of $`U_a|_P`$ to the included $R_a$, divided by $k$, is at most $2b_a$ because $(1-s_j)^2\le1-s_j^2$. The same bound holds for the adjoints by equal total leakage. Telescope a word $W$ using these replacements from the right. Cauchy–Schwarz bounds its normalized trace error by $\sum_{a\in W}\sqrt{2b_a}$ counting repetitions. Thus the virtual squared return is within

$$
2\eta+2\sum_{a\in W}\sqrt{2b_a}
$$

of an actual unitary word model of size $k$. Widen the intervals in [Accuracy](Accuracy.md) accordingly. A contradiction excludes the proposed accurate description on those $k$ levels. It cannot exclude tiny populations outside them.

These inequalities are for exact expectations. For noisy data, bound **all** raw product-of-sign means simultaneously, including moments and the two-chain coefficients' inputs. For $J$ fixed means measured with $N$ independent trials each, half width $\sqrt{2\log(2J/\alpha)/N}$ has total failure probability at most $\alpha$ by Hoeffding and a union bound. Propagate the intervals through the recurrence and each signed sum, bounding $e_k$ strictly away from zero before dividing. Use an upper bound on $\eta$ and lower bounds on $L_a$. If an interval spans zero in the denominator or the error bound is vacuous, abstain. Use fresh validation trials or simultaneous coverage across choices for adaptively selected tests. The sample design for directly observed signs in Accuracy does not transfer unchanged.

## 6. Context

Multiple-copy spectrum and polynomial estimation are established techniques. See [Ekert et al.](https://arxiv.org/abs/quant-ph/0203016) and [Brun](https://arxiv.org/abs/quant-ph/0401067). Related uses of state powers and sequential swaps include [virtual distillation](https://arxiv.org/abs/2011.07064) and [streaming purification](https://arxiv.org/abs/2309.16387). Here the aim is to determine the reachable space and give each reachable level *equal* weight. We claim no priority. The [replay](source.txt) uses synthetic matrices. It does not establish availability of these instruments in nature.
