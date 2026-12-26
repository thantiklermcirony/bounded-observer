# Can different clocks discover a shared geometry?

**Daniel John Murray · Bounded Observer · R195 · Conditional reconstruction**

[Guide](README.md) · [Formal test](Scales.lean) · [Exact and numerical replay](scale.py) · [Saved results](scale.txt)

R193 compared energies in fixed units across changes of frame. Here **each sector may use a different unknown gain at every setting**. The gains need only stay fixed across the processes within that setting. Compare the pattern of changes across processes. A clock that runs twice as fast multiplies the whole column by two. It cannot change the proportions between the entries.

In three spatial dimensions, ten settings suffice under the free-sector law and a stronger participation condition than in R193. A separate seventeen-setting test allows unknown linear laws in all sectors and recovers the laws up to a genuine ambiguity. The calculations are synthetic. Neither test supplies a clock, generates the changes of frame or proves a physical exchange closed.

## 1 · What the clocks report

Use $N\ge2$ sectors and a fixed list of matched processes. Each sector reports one column of signed energy differences per setting. The observation is linear in the local energy difference with a positive gain independent of the process. A constant zero point cancels when the same zero point applies at both ends. Nonlinear readouts or independently drifting gains on each event can destroy the inference.

For each setting separately require **a positive balancing vector**. Multiply each sector's column by its own positive number so the columns sum to zero on every process. This is a linear test on the readings. For a matrix with $N$ columns and rank $N-1$, solve for the null vector, check all signs and fix one coefficient to one. Keep the coefficients fixed for any further validation rows. Existence of a weighting does not by itself prove physical conservation. Include the clock, recoil and any other participants in the account.

Use the following settings in three dimensions.

| Symbol for a balanced column | Operation | Count |
|---|---|---:|
| $E$ | Starting frame | 1 |
| $A_i$ | Forward step along each direction | 3 |
| $M_i$ | Inverse step along each direction | 3 |
| $B_{ij}$ | Ordered positive steps $1\to2$, $2\to3$, $3\to1$ | 3 |

For $d\ge3$ use one orientation of each unordered pair, with each direction first at least once. A directed cycle plus arbitrary orientations on the remaining pairs suffices. In two dimensions use both orders. This is a sufficient list. We make no minimality claim.

For each tested pair require

```math
 C_s=[E_s\ \ A_{si}\ \ A_{sj}],\quad C=[C_1\ \cdots\ C_N],
 \qquad \mathrm{rank}\,C=3(N-1).
```

This rank is unaffected by the separate positive scales. It needs at least $3(N-1)$ matched processes. An isolated pairwise exchange is unnecessary. The ten-setting examples in the replay use exactly this many rows. Additional rows would allow held-out checks.

**Key observation.** For three-vectors $z_s$, if $\sum_s C_s z_s=0$, then the $z_s$ are identical. The kernel contains the three-dimensional subspace of constant triples by balance. The rank leaves exactly these three dimensions. In particular each local $C_s$ is injective, since a kernel vector supported in a single sector cannot be constant unless zero.

## 2 · Recover the geometry in ten settings

Assume R193's free-sector law in each sector's own units. A step has vector $b_i^{\rm move}$, $c_i\ge1$ and Gram entries $g_{ij}$, with $g_{ii}=c_i^2-1$. The move vectors are a full basis in each sector's positive spatial form. Suppress the sector index. On the local starting energy difference $e$ and momentum difference $p$, write $P_i=\langle b_i^{\rm move},p\rangle$. For sign $u=\pm1$ the change is

$$
 e'=c_i e+uP_i,\qquad
 p'=p+\big(P_i/(1+c_i)+u e\big)b_i^{\rm move}.
$$

The same step law must apply in a pair with the stated identification of successive axes. No common starting calibration of these vectors or of the clocks is needed. Write $E=\lambda e$, where $\lambda>0$ combines the starting gain and the balancing weight. Put $V_i=\lambda P_i/c_i$ as a column across the same processes. Absorb the other gains and weights, including factors $c_i$, into unknown positive $t_i,s_i$. Then

$$
 A_i=t_i(E+V_i),\qquad M_i=s_i(E-V_i).
$$

**First step.** Since $M_i=2s_i E-(s_i/t_i)A_i$ balances, the key observation makes $2s_i$ and $s_i/t_i$ common across sectors. Both $s_i,t_i$ therefore agree. This argument applies to either direction in a tested pair. To recover the hidden column from readings, fit $M_i=u_i E-w_i A_i$ and use

$$
 V_i=(2w_i/u_i)A_i-E.
$$

The $V_i$ now balance too. Replacing each $A_i$ by $V_i$ in the triples preserves rank and the constant kernel.

**Second step.** Two forward steps $i$ then $j$ have energy $(c_i c_j+g_{ij})e+(c_j+g_{ij}/(1+c_i))P_i+P_j$. The coefficient $D_{ij}=c_i c_j+g_{ij}$ is strictly positive by the Gram bound. Thus for an unknown positive $\xi_{ij}$,

$$
 B_{ij}=\xi_{ij}(E+a_{ij}V_i+b_{ij}V_j),\qquad
 b_{ij}=\frac{c_j}{D_{ij}},\qquad
 a_{ij}=\frac{c_i(1+b_{ij})}{1+c_i}.
$$

Balance makes the coefficients $\xi_{ij},\xi_{ij}a_{ij},\xi_{ij}b_{ij}$ common. Divide by the first to recover $a_{ij},b_{ij}$ from the readings. Since each direction occurs first somewhere, recover every $c_i$ before solving for the cross terms.

$$
 \boxed{\displaystyle c_i=\frac{a_{ij}}{1+b_{ij}-a_{ij}},\qquad
 g_{ij}=\frac{c_j}{b_{ij}}-c_i c_j .}
$$

The denominators are positive under the assumptions. All Gram entries agree. Matching full bases with those entries identifies each sector's spatial form up to isometry. The projected changes $\lambda P_i=c_i V_i$ balance, so the momenta balance after this identification in the starting conversion units. Every tested setting has a unique positive balancing ray. Indeed a second weighting on its already balanced columns gives a relation between sector triples with coefficients equal to a fixed nonzero triple times the new weights. The key observation forces the weights constant.

This recovers energy conversions on the tested records up to one common factor per setting. It supplies neither an absolute second nor a physical mechanism for making clocks track one another. It does not establish that spatial coordinates agreed before the inferred identification.

## 3 · A failure even when every direction works separately

Take two sectors with the same $c_i=5/4$, and only $g_{12}$ different, zero in one and $9/32$ in the other. Both Gram matrices are positive definite with diagonal $9/16$. Choose opposite columns between sectors for $E,V_i$. In the first sector use the three coordinate columns $e_1,e_2,e_3$ in process space and set

$$
 E=e_1,\qquad V_1=e_2,\qquad V_2=-\tfrac59 e_2+r e_3,\qquad V_3=e_3.
$$

Any such projected momenta exist because the move vectors are bases. This is a synthetic transfer table, with no claim of a scattering process realizing the list. Use allowed gains $t_i=s_i=\xi_{ij}=1$. On the pair $1\to2$, the change in $a$ equals $5/9$ times the change in $b$. The total imbalance is $36r e_3/295$. Every other setting balances. At $r=0$ the two sectors disagree in geometry while all ten tests pass apart from the deficient triple rank. Each two-column test on $E,A_i$ alone still has full local rank. Reversing the pair to $2\to1$ catches this particular failure.

For arbitrarily small positive $r$ all required triple ranks hold but the residual tends to zero at a fixed Gram discrepancy. Finite sensitivity matters.

## 4 · A quantitative margin

Work with a trial set of weights. Use the same $C$ as in section 1. Let $\sigma$ be its least singular value **restricted to triples with $\sum_s z_s=0$**. Suppose a further reading is $Y_s=C_s z_s$. Write $\bar z=N^{-1}\sum_s z_s$. Use Euclidean norms for these lists of errors and the induced operator norm for matrices. This choice of error norm makes no assumption about a physical spatial metric.

```math
 \max_{s,r}\|z_s-z_r\|
 \le \frac{\sqrt2}{\sigma}\left(
 \left\|\sum_s Y_s\right\|+
 \left\|\sum_s C_s\right\|\,\|\bar z\|\right).
```

Subtract the mean triple in each sector and apply the restricted bound. Each pairwise difference has norm at most $\sqrt2$ times the resulting stacked norm. No exact balance of the starting table is presumed here. For a measured matrix within operator error $\eta$ of the true one, subtract $\eta$ from the measured restricted singular value. Enlarge the two residual norms by their respective total error allowances. A nonpositive lower bound on $\sigma$ gives no certificate.

For $Y=M_i$ the triple is $(u_i,-w_i,0)$, giving bounds on both entries and then $t_i=u_i/(2w_i)$. For $Y=B_{ij}$ in the original $C$ basis the triple is $(h,k,l)=\xi(1-a-b,a/t_i,b/t_j)$. Thus $\xi=h+k t_i+l t_j$, $a=k t_i/\xi$, $b=l t_j/\xi$. Propagate the bounds through these expressions and the boxed formulas. For example, if $X,Y$ bound absolute values, $|y|\ge m>0$ and $\Delta$ denotes maximum pairwise difference, use

$$
 \Delta(xy)\le X\Delta y+Y\Delta x,\qquad
 \Delta(x/y)\le\Delta x/m+X\Delta y/m^2 .
$$

Upper and lower bounds on the fitted quantities must include uncertainty. One way to bound $`\|\bar z\|`$ uses $`\|z_s\|\le\|Y_s\|/\sigma_{\min}(C_s)`$ on each full local triple with the same error allowances. If an essential denominator cannot be bounded away from zero the geometric estimate can be uninformative. The replay checks the coefficient inequality on 100 perturbed tables.

## 5 · What if the transport law itself is unknown?

A distinct test in three dimensions uses **seventeen settings**. Assume at most $n=4$ real components per sector, a fixed row reading energy, and repeatable invertible linear maps $T_{si}$ acting on each initial process vector. Each row output can again have a positive unknown gain depending on sector and setting. No boost formula is required. Word order below is execution order.

1. Take the $n$ words $F=(\varnothing,1,2,3)$. Require positive balance and joint rank $n(N-1)$ of their sector columns as in section 1. The resulting local matrices $R_s$ of these four columns are injective. This forces dimension four and an invertible basis of reading rows in each sector.
2. Add a reference word $q$ such as $(1,2,3)$. Require its balanced column to have all four coordinates nonzero in each local basis. Verify this condition from the data.
3. For each $i$, prepend $i$ to each word in $F$ and to $q$. This adds twelve distinct settings in the displayed example, since prepending to the empty word repeats a single step. Require positive balance in every setting.

Every local column lies in the image of $R_s$ by the dimension bound. The constant-kernel argument makes its coefficient vector common across sectors. Regard the coefficients as a row $r_w$, so the column is $R_s r_w^\top$. The rows for $F$ are the coordinate rows. Let $u=r_q$. For generator $i$ make the matrix $D$ with rows $r_{if}$ for $f$ in $F$ and solve $vD=r_{iq}$. Then a common representative of the transport is

```math
 \widehat T_i=\mathrm{diag}(v_k/u_k)\,D .
```

To see why, put the physical transport in the local basis of the four balanced reading rows. Its rows are positive multiples of the rows of $D$, since prepending $i$ acts on the input before the reading. Applying $u$ to this matrix must give a positive multiple of $r_{iq}$. Invertibility of $D$ fixes the row factors up to that one multiple. The signs of $v_k/u_k$ must therefore be positive. A zero or wrong sign rejects these hypotheses.

Normalize each representative by $|\det\widehat T_i|^{1/n}$ and solve $T_i^\top H T_i=H$ for a common symmetric $H$ using these normalized matrices. This tests the existence and signature of an invariant form for the normalized transport. The exact example gives a one-dimensional solution with Lorentz signature. A positive-definite invariant form is excluded in that example. A generic collection of linear maps need not pass this test.

**A remaining freedom.** Replacing each actual generator in one sector by $k_i T_i$ for arbitrary $k_i>0$ leaves every measured direction unchanged. Inverse words with reciprocal gains do not resolve it. A scalar factor per generator can be hidden by a corresponding gain per word. Thus the test alone establishes a common projective action. It cannot require physical volume preservation. Under the tested models every longer word has a predicted column direction, offering a check beyond the data used for fitting.

**How to check that freedom.** Suppose the normalized representative is a pure boost with a known energy row in the recovered basis, and reverse really implements its inverse. Use a local process combination with nonzero starting energy and zero projected momentum along $i$. It can be chosen as a linear combination of the full-rank process list by setting the normalized forward and reverse energies equal. This needs only local ratios. Now compare the two **actual** transformed energies of that combination at one internal readout with the same gain on the two branches. Their ratio is $k_i^2$. Equality forces $k_i=1$. More generally divide the observed ratio by the normalized prediction on any combination with both outputs nonzero. A single such independent comparison per unrestricted generator in a sector suffices. A branch-dependent meter defeats the check. The replay includes a hidden dilation by two, invisible on all word directions but giving a ratio of four at this port.

The stronger test replaces assumed free-frame dynamics with a dimension bound, repeatability, rank, positive balance and a measured invariant-form check. Additional physical input is needed to implement the comparison, justify the absence of omitted channels, and associate the resulting cone with propagation in nature.
