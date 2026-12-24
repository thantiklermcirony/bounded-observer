# Calibrating 264 unequal routes

[R98](../README.md) · [R97 tags](../../R97/Label/README.md) · [Banks](../../R97/Bank/README.md) · [Gains](../../R97/Gains/README.md) · [Blind detectors](../Blind/README.md) · [Code](check.py) · [Results](results.txt)

**Seven conditional readings suffice to identify the register family, both retained gains relative to the mean changed gain, and the detector response.** Each of the 264 directed changes may have a different positive weight. To recover all 264 relative weights together with the gains and detector takes 268 readings in the generic case, and we give a design attaining this count. A separate averaging procedure reconstructs what an equal-weight apparatus would have recorded.

These are population statements about a finite apparatus. We assume the [addressable preparations](../../R95/Probes/README.md), a faithful selector of occupied labels **before** one common binary detector, a single shared excitation and matched excited energies. We do not need an absolute clock, equal sampling delays or knowledge of the detector's losses. Untrusted selection is a different problem studied in [Blind](../Blind/README.md).

## 1. Which dynamics survive?

A directed route $e=(i,j)$ names a changed endpoint $i$ and one of its 11 possible partners $j$ in the same bank. Give its R97 amplitude a factor $\sqrt{w_e}$ common to its odd modes. Different routes remain orthogonal. Let $d_i=\sum_j w_{ij}$ and keep the central and spin squared gains $T,X>0$ uniform, with equal gain across the three spin modes. These weights belong to the Hamiltonian. A separate detector acts only after the evolution.

An address $P$ fixes the local occupations. From the R97 odd squares, the multipliers and changed weights are

```math
c_i(P)=\begin{cases}
2 &\text{real four-mode},\\
3 &\text{complex active doublet},\\
6 &\text{complex vacancy},
\end{cases}
\quad
O_M(P)=\sum_{(i,j)\in M}c_i(P)w_{ij},\qquad
O(P)=\sum_i c_i(P)d_i.
```

The mask $M$ selects any subset of changed labels. Every other occupied label is negative, and blanks are excluded. For opposite charges $k,-k$ and common twice-spin $\ell$, the unchanged norm squared is

$$
U_{k,\ell}=C_k T+(864-2\ell(\ell+2)/B)X,\qquad
C_k=288-2k^2/A .
$$

Here $(A,B)=(1,1)$ or $(2/9,2/3)$ for real or complex. The notation also uses $A,B$ as preparation names. On the complex branch the left and right banks have $8+k$ and $8-k$ active sites. The unchanged collective charge and spin operators preserve each local occupation. Hence the address and the collective labels can be fixed together, and the R97 two-level reduction applies with

$$
\xi=U_{k,\ell}+O(P),\quad
\Omega^2=\Delta^2+4g^2\xi,\quad
p_M=\Pr(M\mid\mathrm{occupied})=O_M(P)/\xi .
$$

The fraction holds at any delay of positive yield, or after arbitrary time averaging with positive yield.

* **Real.** $O=2\sum_i d_i$ is scalar on the entire space. Neither the spectrum nor the all-change fraction sees the uneven distribution.
* **Complex.** $O=3\sum_i d_i+3\sum_{i\ \mathrm{vacant}}d_i$. It is independent of all neutral addresses exactly when the 24 row sums $d_i$ agree. Exchange one vacancy and one active site to prove necessity. At fixed oriented $k=2$, independence within the banks requires only constant row sums separately in each bank. Reversal tests the difference between them.
* **Mask calibration.** Over all neutral addresses $O_M=\rho O$ holds in the real case exactly when the selected total route weight is the fraction $\rho$ of the whole. In the complex case it requires $\sum_{j:(i,j)\in M} w_{ij}=\rho d_i$ at every endpoint. Apply the preceding exchange argument to the residual row sums, whose common value must vanish. Merely counting selected partners can fail.

For a superposition or mixture of addresses at fixed $k,\ell$, each occupied yield $Y_\xi(t)$ reweights the conditional fractions. Cross terms vanish for the given masks because the compressed weights are diagonal in address. For $U>0$, different populated $O$ give different $O/\xi$. They cannot combine into a constant all-change fraction at every time. A constant would force a linear combination of the distinct $\sin^2(\Omega t/(2\hbar))$ to vanish identically, forcing each coefficient to vanish by independence of the cosine frequencies.

**A flatness test.** On the complex branch use one $k=2$ preparation. In each bank choose a spanning tree of the active-vacant bipartite graph and separately swap the two ends of each tree edge from the original address. Add one bank reversal. Equality of all 24 all-change readings is equivalent to global row flatness. Each of the 22 swaps tests a row difference, and reversal compares bank means. The detector need only be common and injective. This count is sharp for equality comparisons of the all-change probability at these fixed $|k|,\ell$. Fewer than 24 settings give fewer than 23 linear contrasts on the 24 row sums, leaving positive nonconstant solutions near a constant vector. No such permutation test can recover the allocation **within** a row.

## 2. Seven readings without any flatness assumption

Use $A=(+4,0)$ as anchor and $AB=(+4,2)$ at the same address. Divide endpoints by **physical position** into three sets of eight. In the complex candidate, $V$ consists of the eight right vacancies of $A$. Split the 16 active sites into $I_1,I_2$, each six left and two right. Use the same masks on the real candidate regardless of its local signs. Each mask includes all partners of its selected sites.

Let $q=O_A/\xi_A$ and $H(t)=F(qt)$, where $F$ is a fixed nonconstant fractional-linear response without a pole on $[0,1]$, as in [Gains](../../R97/Gains/README.md). Use the following settings in order.

| Row | Preparation | Positive changed routes | Reading |
|---|---|---|---|
| 1 | $A$ | None | $y_0=H(0)$ |
| 2 | $A$ | All | $y_1=H(1)$ |
| 3 | $A$ | $V$ | $y_V=H(v)$ |
| 4 | $A$ | Complement of $V$ among changes | $y_c=H(1-v)$ |
| 5 | $A$ | $I_1$ | $H(i_1)$ |
| 6 | Oriented $G=(-2,0)$ below | $I$ | $H(\chi i/D)$ |
| 7 | $AB$ | All | $H(t_{AB})$ |

Here $v,i_1,i_2$ are the three shares of $O_A$. To recover $H$ even with unknown $v$, write

$$
H(t)=\frac{y_0(1-t)+\lambda y_1t}{1-t+\lambda t},\qquad
R(y)=\frac{y-y_0}{y_1-y}.
$$

The positive endpoint denominator ratio satisfies $\lambda=\sqrt{R(y_V)R(y_c)}$ since $R(H(t))=\lambda t/(1-t)$. This works also for decreasing detectors and equal complementary readings. Thus

$$
H^{-1}(y)=\frac{y-y_0}{y-y_0+\lambda(y_1-y)}.
$$

Infer $v,i_1$ and $i_2=1-v-i_1$. Choose the smaller share $i$ and its set $I$, breaking ties consistently. In the complex candidate make exactly $I$ vacant at $G$. Then all $V$ become active, and the banks have six and ten active sites. This is a fresh reversed and permuted preparation. In the real candidate request the corresponding reversed charges. The changed weight of $I$ is multiplied by $\chi$ and the total changed weight by $r$,

```math
(\chi,r)=
\begin{cases}
(1,1)&\text{real},\\
(2,1-v/2+i)&\text{complex}.
\end{cases}
```

**One strict separation.** Put $D=\xi_G/\xi_A$. It is a convex combination of $r,C_2/C_4,1$ with strictly positive weights $q,C_4 T/\xi_A,864 X/\xi_A$. In the real case $C_2/C_4=280/256>1$. In the complex case it is $252/144=7/4$, and $r\le3/2-v<3/2$ by the choice of $I$. Therefore the directly inferred ratio obeys

$$
\boxed{z=H^{-1}(y_6)/i=\chi/D
\quad <1\ \text{real},\qquad >8/7\ \text{complex}.}
$$

This uses no threshold on uncalibrated click probabilities. An almost empty selected group or nearly flat detector still makes finite estimation difficult.

**A tolerance on the recovered shares.** Suppose both candidate shares $i_j$ and the inverted sixth reading are estimated within $1/32$ relative error, including calibration uncertainty. Selecting the estimated smaller group gives true $i\le33(1-v)/64$ even if the order flips. Consequently $r<7/4$ still holds on the complex branch. The estimated ratio is below $33/31$ on real and above $(8/7)(31/33)$ on complex. The threshold $15/14$ lies strictly between them. This is an error requirement on inferred fractions. Arbitrarily poor detection and tiny shares preclude a uniform trial budget.

**Reconstruction.** Now $D=\chi/z$. Write $t=T/\xi_A$ and $x=X/\xi_A$. Row 7 and the two strength equations give

$$
x=\frac{B}{16}(1-1/t_{AB}),\qquad
t=\frac{D-r-(1-r)864x}{C_2-rC_4},\qquad
q=1-C_4t-864x .
$$

The second denominator is 24 on the real branch and exceeds 36 on the complex branch. The mean directed weight $\bar w$ and the detector follow from

```math
\frac{\bar w}{\xi_A}=\frac{q}{264}
\begin{cases}
1/2&\text{real},\\
(1-v)/3+v/6&\text{complex},
\end{cases}
\qquad F(p)=H(p/q).
```

Require positive shares and gains, $`0<q<1`$, a pole-free physical response on $[0,1]$, and reproduction of the readings. Conversely the three anchor shares can be distributed positively within the groups and divided by their local $c_i$ to supply compatible individual weights. The all-change readings for $G$ and for $B$ at that same address are held-out predictions $H(r/D)$ and $H(r/(D-16x/B))$. The original fixed switch need not connect the two differently oriented addresses. In fact a small $r$ can reverse the ordering of $\xi_G$ and $\xi_A$ here. Applying the external line interpretation requires a separate check of levels and probes.

## 3. All 264 weights, with a lower bound

Replace rows 1–5 by **266** anchor readings. Use none, all, 263 singleton routes, and the complement among changes of one measured singleton. The same complementary formula finds $H$. Invert each singleton to get its share $s_e$ of $O_A$ and recover the last share by subtraction from one. Sum by group, then use rows 6 and 7 unchanged. The result is

$$
w_e/\xi_A=q s_e/c_i(A).
$$

Only the overall scale and absolute detector retention remain free. The count is generically minimal among protocols taking one conditional frequency per query from a fixed finite menu of addresses and masks, even adaptively. Within either known family there are $264+2-1=265$ continuous weight parameters up to scale and three detector parameters on an open set. Each fixed query list is a rational map in a local parameter chart. With fewer than 268 readings its maximal-rank points have positive-dimensional local fibers by the constant rank theorem. These points form an open dense set by nonvanishing of a maximal minor, or the map is constant. Intersect these sets for the finitely many possible lists. At such a point the fiber for the realized list produces the same answers and hence the same adaptive choices. This lower bound concerns complete recovery. We make no optimality claim for the seven aggregate readings.

## 4. Synthesizing equal routes

The mean weight already determines the hypothetical uniform R97 device. There is also a direct averaging identity. Transport a logical address by the two bank orientations and 12 common cyclic site shifts. Independently rotate the 11 partner **label slots** at each endpoint by one common shift. The last operation is a mask relabeling, which need not be the permutation induced by moving the partner sites. Each logical directed route visits each physical route exactly once in these 264 choices. Transport every logical mask with the same change of labels.

On each setting undo $F$ first. Let $q_\pi$ denote the full changed fraction and $p_{M,\pi}$ the masked fraction. Since the unchanged weight $U$ stays fixed,

$$
\frac{p_{M,\pi}}{1-q_\pi}=\frac{O_{M,\pi}}U,\qquad
\boxed{p_M^{\rm uniform}=
\frac{\langle p_{M,\pi}/(1-q_\pi)\rangle}
{1+\langle q_\pi/(1-q_\pi)\rangle}} .
$$

The numerator averages to $\bar w\sum_{(i,j)\in M}c_i/U$ in logical coordinates. It is the **squared transition weight** that adds. Directly averaging conditional fractions fails by strict concavity of $O/(U+O)$ whenever $O$ varies. Pooling raw counts also mixes in the unknown yields. For total strengths alone, 24 address choices suffice. For every logical singleton to reproduce the mean of arbitrary independent physical weights by a design that assigns it to one physical route per choice, all 264 choices are necessary. Otherwise one physical weight is missing from its average. Their average squared splitting equals the squared splitting of the uniform model. This does not imply a common measured spectral line.

**A different physical device.** Instead give the 264 maps $V_\pi$ a common empty sector, orthogonal occupied labels with the same detuning, and coupling map $\widetilde V=264^{-1/2}\bigoplus_\pi V_\pi$ interpreted as a vertical stack on one input. Then $\widetilde V^\dagger\widetilde V=\langle V_\pi^\dagger V_\pi\rangle$ and likewise for the transported mask projectors. This realizes the uniform squared weights in actual bright evolution. It costs coherent routing and the shared excitation restriction. Adding amplitudes in the same output would introduce interference terms. For total strengths and changed-endpoint labels alone, stacking 24 transported addresses suffices. Each logical site sees the average of all physical row sums. A uniform independent random shift of the 11 recorded partner slots before detection then reproduces the finer uniform mask **probabilities**. This last step uses separate randomness and makes no assertion of coherent equivalence.

## 5. Two failure controls

* Give two real endpoints in one bank changes of $+1/2,-1/2$ in partner slots one and two from a unit baseline, with opposite modifications on the second endpoint. Every row sum and every common slot sum in that bank is unchanged. Even rotating the same slot masks on both rows misses the defect. A singleton distinguishes it.
* Weight every left complex route by two and every right route by one. With $T=X=1$ and positive left charges, the strengths are $(2634,2460,2610,2436)$ in $G,A,B,AB$ order. The spectrum still forms a rectangle. Its cross ratio is $841/16$ while the all-change cross ratio is $1653/253$. Mixing the two $A$ orientations makes the conditional reading time dependent.

Run **python -B check.py** with the standard library. Exact rational tests cover both inversions, flatness rank and the transported averages. The final timing illustration uses floating point. These results assume strictly positive path gains, stable post-selector response and positive retained yields. They do not calibrate unknown losses acting separately on individual paths before selection.
