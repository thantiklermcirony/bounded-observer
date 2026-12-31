# Reading every bounded integer relation without knowing the source

**R479 audit · [R478 clock calculation](../Draft-R478/Clock.md) · [Checks](circuits.py) · [Transcript](circuits.txt)**

**Result.** Two integer clock models induce identical limiting channels exactly when their bounded integer kernels agree, provided the source law is the same. A single product preparation lets the reader recover the entire bounded kernel, even with an unknown common source sign or unknown independent prior on that sign. A fixed local four-outcome measurement suffices. The argument compares probability laws, so it requires independent runs to estimate the moments. It does not infer a clock law from one realization.

## 1. Scope and necessity

There are $s$ labelled banks, $m_j$ devices per bank, all at identical elapsed tick $r_j\cdot T$ within bank $j$. Use nonzero nonnegative integer rate rows, zero delays, independent long uniform windows as in R478 and one static common basis source per run. The launches and reads have no access to the ticks. Put

```math
 K=\{d\in\mathbb Z^s:\sum_j d_j r_j=0\},\quad
 K_m=\{d\in K: |d_j|\le m_j\}.
```

Different models can use different numbers of underlying independent ticks.

Each device contributes a frequency $k_{jc}$ of norm zero or two in $\ell^1$. Write $H_j=\sum_{c=1}^{m_j} k_{jc}$. Surviving tuples must satisfy $\sum_j r_j\otimes H_j=0$. This holds exactly when the vector with entries $H_j\cdot x/2$ belongs to $K_m$ for **every** angle sign vector $x$. Entries are integers within budget. The converse follows because sign vectors span. Thus $K_m$ determines every surviving tuple, including for general preparations and passive references. Identical $K_m$ implies identical channels at fixed source. The argument also permits matching fixed delays when comparing two models.

For independent hidden ticks per bank the bounded kernel contains only zero. Repetitions in a single bank can carry information about the source in either model. The test here concerns the clock law itself.

## 2. A product launch working for both source signs

Replace the two different branch spins in R478 by the **same** $K_{\rm spin}=(7X+\sqrt5 Z)/3$ positive eigenstate $u$. Launch display $a$ in $Z_a=+1$, display $b$ in $X_b=+1$, the spin in $u$, vertex zero and route $v$. In the ordered flip basis $(-,+)$ of display $a$, read either Pauli $X$ (ordinary $Z_a$) or Pauli $Y$. Denote the conditional means by $F,G$. They are the real and imaginary parts of the overlap of the two evolved carriers.

Write $h=\sqrt6/8,\ p=\sqrt{1-(1+h)^2/4}$. The left flip sector has angle coordinate $0$ for eigenvalue $\sqrt6$. The right has distinct leaf coordinates $\lambda$ with weights $w_\lambda=\langle u,0|P_\lambda|u,0\rangle\ge0$ summing to one.

* At source $+$ the leaves are $\lambda=\pm\sqrt{10-28\delta/3}$ for $\delta=\pm1$, with $w_\lambda=(1+(\sqrt6-14\delta/(3\sqrt6))/\lambda)/4$.
* At source $-$ the two active leaves are $\lambda=\sqrt6\pm2$, with weights $1/2$. The commuting sector of eigenvalue $+\sqrt6$ contains the launch and the two vertex-flip projections have equal weights.

Set $g=\lambda/8,\ q=\sqrt{1-(1+g)^2/4},\ A=(1-h)/(8p),\ B=(1-g)/(8q)$ and $D=(5/2-h-g-hg)/(16pq)$. All three $A,B,D$ are positive since $`0<h<1/3`$ and $|g|<3/5$. For $\epsilon,\eta=\pm1$ the only possible modes are
$$
 k=-\epsilon e_0+\eta e_\lambda,\qquad
 F_k=a_k=w_\lambda(1/4+\epsilon\eta D),\qquad
 G_k=i b_k=i w_\lambda(\epsilon A+\eta B).
$$
Indeed the unseparated overlap coefficient from the R478 plane calculation is $w_\lambda[(1/2-\epsilon A)(1/2-\eta B)+\epsilon\eta(3/4-hg)/(8pq)]$. Its even and odd parts give the formulas. Hence $a_{-k}=a_k$ and $b_{-k}=-b_k$.

For any integer $M\ge2$, define
$$
 S_M=\sum_k a_k^M,\qquad Q_M=\sum_k a_k^{M-2} b_k^2.
$$
Both are strictly positive, with **source-independent lower bounds**
$$
 S_M\ge16^{1-M},\qquad Q_M>16^{1-M}/9 .
$$
For each leaf sum over $t=\epsilon\eta=\pm1$ twice. In the first sum the even powers of $D$ remain. In the second sum expand $(1/4+tD)^{M-2}(A+tB)^2$. All retained terms are nonnegative. The constant contributions alone give $4(1/4)^M\sum w_\lambda^M$ and $4(1/4)^{M-2} A^2\sum w_\lambda^M$. Use $\sum w_\lambda^M\ge4^{1-M}$ and $A>1/12$.

## 3. Recovering the bounded kernel

Process profiles $0\le n\le m$ in any order extending componentwise order. Begin with $0\in K$. A lower relation at $n$ means $v\in K$ with $|v|\le n$ and $|v|\ne n$, where absolute values are componentwise. Lower relations are already known. Full relations at this step have $|d|=n$.

1. **Sum test.** Form all sums of two lower relations with full absolute profile $n$. If there is at least one, retain all these sums and finish this profile. Indeed given one full $d$, every other full $d'\ne\pm d$ is the sum of $(d'+d)/2$ and $(d'-d)/2$, both integral lower relations. Negatives are included.
2. **Parity test.** If a lower $v$ has $v\equiv n\bmod 2$ componentwise, skip this profile as empty. Any full $d$ would split into $(d+v)/2$ and $(d-v)/2$, contradicting the empty sum test. Both halves are lower since at some coordinate $`|v_j|<n_j`$.
3. **Measurement.** For every remaining profile there is either no full relation or a unique pair $\pm d$. Take $n_j$ devices per bank and the product of their $F$ readings. Its limiting mean is zero in the first case and $S_M$ in the second, with $M=\sum n_j$. Choose one active bank $i$ and orient $d_i>0$. For each other active bank $j$ replace one $F$ by $G$ in each of $i,j$. The mean is $-\mathrm{sign}(d_i d_j)Q_M$. This gives every sign. A singleton profile is empty since rows are nonzero.

**Proof of the measurement step.** Every surviving mode tuple has aggregate columns in $K$. The column of anchor signs is congruent to $n$ modulo two and has absolute profile bounded by $n$. The two skips guarantee any such column is a full $\pm d$, if it exists. Each copy in a given bank must therefore have the corresponding anchor sign. The same argument applies to **every signed sum of the leaf columns**, since each copy uses exactly one leaf with coefficient $\pm1$. Flipping one leaf sign changes such a sum by twice its column. Every leaf column is consequently $0$ or $\pm d$, and at least one is nonzero. A full column exhausts all copies, so there is exactly one active leaf. Thus every surviving tuple assigns one common mode $k$ to copies at positive banks and $-k$ to copies at negative banks. Every such assignment survives. The two product formulas follow by even and odd symmetry. No subtraction of smaller moments is required.

This proves the converse to Section 1. The measured nonzero profiles give precisely those relations which cannot be split into two nonzero sign-compatible relations. For a step 1 sum $d=u+v$, $|u_j|,|v_j|\le |d_j|$ and $u_j+v_j=d_j$ already force both terms to have the sign of $d_j$ or zero in every coordinate.

## 4. What the data cost

With separate binary readings, all subcollections can share data from the all-$`F`$ setting and one setting for each pair of banks using $G$ on the first copy in each chosen bank. Always take initial segments within banks. Alternatively the four positive effects
$$
 E_{y,z}=(I+(yX+zY)/\sqrt2)/4,\qquad y,z=\pm1
$$
on each display $a$ sum to identity. The conditional means of $y,z$ are $F/\sqrt2,G/\sqrt2$. Different copies are used for different factors. Thus one fixed local measurement gives every required product, scaled by $2^{-M/2}$. These are product launches with ordinary display access and a fixed final choice. No coherent read across devices is required.

With $L=\sum_j m_j$, the latter procedure has gap at least $\gamma=2^{-L/2}16^{1-L}/9$ between a required nonzero mean and zero. Threshold at $\gamma/2$. For independent limiting runs, a union bound and variance at most one give error probability at most $4P/(N\gamma^2)$ for $N$ runs and $P=(1+\binom{s}{2})\prod_j(1+m_j)$ candidate products. This conservative estimate grows rapidly with budget. All signs and margins hold independently of the common source, so averaging an unknown source prior preserves them.

There is no uniform finite-window separation over unbounded rates. For a fixed finite window starting at zero compare $(T,T)$ with $(T,(1+q)T)$ at budget $(1,1)$. Choose positive $q$ with all ten $e^{iq\theta_\ell}$ arbitrarily close to one by pigeonholing the simultaneous phases into small boxes. The finite-window launched evolutions become arbitrarily close although their limiting bounded kernels differ. For any fixed finite family of rate models the limiting tests do converge uniformly over window starts by the finite geometric sums of R478.

## 5. Failure cases and checks

Coordinatewise minimal absolute profiles alone are insufficient. At unit budget the rows $(1,1,2)$ and $(1,1,3)$ have the same minimal profile $(1,1,0)$. Only the former has $(1,1,-1)$. The rows $(1,1,3,5)$ and $(1,1,5,3)$ agree on smaller relations and the full all-$`F`$ moment. Switching the first and fourth readings to $G$ reverses the sign. On $(1,1,2,2)$ multiple full orientations coexist, so omitting the sum test can invalidate the single-mode argument.

[circuits.py](circuits.py) checked the reconstruction against direct integer enumeration on 2,218 matrices and 41,375 profiles. It also propagated the physical route matrices through tick 256 for each source and multiplied the Laurent polynomials directly on selected examples, including repeated banks of unequal sizes and two independent hidden counts. The latter checks are numerical. The analytic proof supplies the bounds. The result identifies the bounded kernel, with no claim to recover absolute rates, the number of independent hidden counts, or physical time itself.
