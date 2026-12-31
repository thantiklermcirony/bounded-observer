# Two quiet paths for a fixed qubit experiment, three when the frame drifts

**Daniel John Murray · Bounded Observer · R482 · 31 December 2026 · Research draft**

[Main paper](Main.md) · [Arbitrary dimension](Three.md) · [R481 readout](../Draft-R481/Trial.md) · [Reproduction](fixed.py) · [Transcript](fixed.txt)

A qubit on a bypass can give the other qubits a reference even if it carries no prepared direction. Two such qubits suffice to identify the order-sensitive return for every fixed triple of paths. One can fail even with unlimited trials. When a common rotation of the three active outputs can change independently on every trial, **three bypasses are necessary and sufficient** in the worst case. The third lets the observer take a comparison in one trial that the two-bypass method assembles across trials.

## 1. What the reader can do

All $3+m$ qubits start independently maximally mixed. The three active qubits pass once in parallel through $A,B,C$, respectively. The other $m$ pass unchanged. Before and after that stage one may permute slots and measure the two eigenvalues of a swap using the corresponding orthogonal projectors, preserving the state within each eigenspace (Lüders update). Finite adaptive sequences and classical memory are allowed. Each new trial starts fresh. No quantum register survives into the next trial. A calibrated complex superposition of permutations is an additional resource outside the model.

In the fixed problem $A,B,C$ are unknown and constant. In the drifting problem the triple is independently redrawn from a common distribution across all settings. The obstruction already occurs for one fixed triple multiplied on the left by a common random rotation. The thresholds concern exact probabilities. We also bound errors for one finite set of measurements.

Remove scalar phases and represent a qubit unitary by its unit quaternion, with $q=(w,v)$ acting as $wI-i v\cdot\sigma$. Here $\sigma$ lists the three Pauli matrices. Write $R_i$ for the corresponding real three-dimensional rotation. Put $g_{ij}=q_i\cdot q_j=\mathrm{Tr}(U_i^\dagger U_j)/2$. For each active index $i$, write $j,k$ for the other two, and define
$$
 x_i=g_{jk},\quad k_i=x_i^2,\quad p_i=g_{i4},\quad r_i=p_i^2,\quad t=x_1x_2x_3 .
$$
Slot 4 is a bypass. If it is absent, omit $p_i,r_i$. The active Gram determinant is $\Delta=1-\sum_i k_i+2t$. In the R481 convention,
$$
 T=8t,\quad K=2-4\Delta,\quad J=2\Delta,\quad
 F=(\textstyle\sum_i k_i+6t)/9 .
$$
Indeed, left multiplication by $q_1^{-1}$ makes the first quaternion the identity. The Gram determinant is the squared area spanned by the vector parts of the remaining two. Their difference of products in the two orders is twice their vector cross product. Taking the normalized squared commutator gives $J=2\Delta$. Substitution gives the [specified memory score](../Draft-R481/Six.md). The formulas are invariant under either lift of each rotation to a quaternion.

## 2. Which comparisons are possible?

Write $S_{ij}$ for swap and $D_{ij}=2S_{ij}-I=\sum_a \sigma_a^{(i)}\sigma_a^{(j)}$. With $V$ the product action on all slots, define
$$
 \langle X,Y\rangle_V=2^{-(3+m)}\mathrm{Tr}(YVXV^\dagger).
$$
Disjoint swaps commute. Weighting their measured signs $s$ by $2s-1$ and multiplying over each end gives this pairing of the two corresponding products of $D$ operators. This follows by summing the orthogonal projectors with their weights, using the maximally mixed input.

**Completeness at small size.** Each branch, including an adaptive branch, gives a real symmetric state before the stage and a real symmetric backward effect after it, up to normalization. Each is in the span of permutations because the Kraus factors are real combinations of permutations. Thus each commutes with all simultaneous rotations. In a Pauli expansion, the subset of slots carrying a Pauli matrix instead of identity is called its support. Distinct supports are orthogonal under the pairing because rotations preserve support.

Up to five slots, the only terms needed are the identity, the pair dots $D_{ij}$ and the three disjoint products of pair dots on each four-slot support. To see this, half turns about each axis require the three axis counts to have the same parity. For an odd support the number of $Y$ factors must then be odd, excluded by reality. For two slots the surviving equal-axis coefficients coincide by signed axis permutations. For four slots these rotations leave three possible coefficients for two different equal-axis pairs, one per pairing. The coefficient for four equal axes is their sum. This follows by rotating the common axis onto the bisector of two axes, expanding, and equating the two values. The three disjoint dot products have exactly these patterns. This argument also proves that equality of the entire pairing table implies indistinguishability under every permitted sequence.

**Values of the table.** For a matching paired with itself each pair contributes
$\mathrm{tr}(R_i^tR_j)=4g_{ij}^2-1$. For $xy|zw$ before and $xz|yw$ after, summing the repeated Pauli axes gives
$$
 M=\mathrm{tr}(R_yR_x^tR_zR_w^t)
   =4[\mathrm{Re}(q_y\overline q_x q_z\overline q_w)]^2-1 .
$$
The scalar part inside the square is
$g_{xy}g_{zw}+g_{xz}g_{yw}-g_{xw}g_{yz}$ plus a signed oriented four-volume. This multilinear identity can be checked on quaternion basis elements. Three pair identifications have signs $+,+,-$, all four equal give 1, and four different elements give the alternating tensor. All remaining terms vanish. Reversing the pairings exchanges $y,z$ and changes only the volume sign. Thus averaging $(1+M)/4$ over the two orders gives the square of that dot combination plus the four-vector Gram determinant.

**Direct data.** In practice the product of the two raw swap signs for a repeated pair has mean $g_{ij}^2$. For two different matchings the product of all four raw signs has mean $(1+M)/16$. Expand each swap as $(I+D)/2$. Only the empty and full supports match. Consequently four times this product measures $(1+M)/4$ in expectation.

## 3. A fixed pair that defeats one bypass

Use these rational quaternions, with the coordinates in the order $w,X,Y,Z$,
$$
 A=(1,0,0,0),\quad B=(1,1,1,1)/2,\quad
 C_+=(1,1,1,-1)/2,\quad C_-=(1,-1,-1,-1)/2 .
$$
All squared pair dots on the three active slots equal $1/4$. The values of $(T,K,F)$ are $(1,0,1/6)$ and $(-1,2,0)$. Without a bypass the entire table agrees. With one bypass the raw $12|34$ to $13|24$ product distinguishes the devices in this frame, giving 0 and $1/4$.

Now put $Q=B-C_+=(0,0,0,1)$ and physically apply $Q^{-1}A,Q^{-1}B,Q^{-1}C_\pm,I$. Multiplying all outputs by $Q$ leaves the statistics invariant, so compute instead with $A,B,C_\pm,Q$. For both choices $p=(0,1/2,-1/2)$. The volume vanishes since all four vectors lie in a common three-dimensional subspace. The three products $x_i p_i$ are $(0,1/4,-1/4)$ in both cases. The squared dots agree and, in order $12|34,13|24,14|23$, the entire four-slot table of dot products in Section 2 is

```math
 \begin{pmatrix}0&-1&0\\-1&0&0\\0&0&0\end{pmatrix}.
```

This single common rotation, fixed across trials, hides the distinction from every one-bypass reader. Both target scores remain unchanged.

## 4. A stable reconstruction with two bypasses

Measure 15 settings. Every listed expectation lies in $[0,1]$.

1. Six repeated pair settings give $k_i,r_i$.
2. Three crossed settings on $4,j,k,5$ in that order as $x,y,z,w$ give $d_i=(2p_jp_k-x_i)^2$. The two bypass quaternions agree, so the volume vanishes.
3. Six crossed settings on $4,j,k,i$, in both orders of the two matchings, give the two readings whose average is $W_i$. With $a_i=x_i p_i$ and $\delta$ the four-vector Gram determinant, $W_i=(a_j+a_k-a_i)^2+\delta$.

Define

```math
 \begin{aligned}
 h_i&=r_jr_k+(k_i-d_i)/4=p_jp_k x_i,\\
 L_i&=\tfrac12\left[W_j+W_k-W_i-1+
   \sum_{\ell=1}^3(r_\ell+k_\ell-2r_\ell k_\ell-2h_\ell)\right].
 \end{aligned}
```

Two identities drive the reconstruction,

```math
          k_i L_i=(k_i-4h_i)t,\qquad
          h_1 h_2 h_3=r_1r_2r_3\,t .
```

For the first, expansion by cofactors gives
$`\delta=\Delta-\sum_i r_i(1-k_i)+2\sum_i h_i-2\sum_{i<j}a_i a_j`$ even for a singular Gram matrix. Substitution yields $L_i=t-4a_j a_k$. The second identity is immediate. Using both avoids division by a nearly vanishing spectator overlap.

**Estimator.** Suppose the 15 estimated expectations, including the factor four on crossed settings, have absolute errors at most $\eta$. Clip them to $[0,1]$ and calculate the hatted quantities by the same formulas. Relabel so $\hat k_1\le\hat k_2\le\hat k_3$.

* If $\hat k_2\le255\eta$, return $\hat t=0$.
* Otherwise, if either $i=2,3$ has $|\hat k_i-4\hat h_i|\ge\hat k_i/8$, return $\hat t=\hat k_i\hat L_i/(\hat k_i-4\hat h_i)$ for one such index.
* Otherwise return $\hat t=\prod_i\hat h_i/\prod_i\hat r_i$.

Then **$|\hat t-t|\le256\eta$**. In particular the rule is exact at $\eta=0$, including singular cases. It gives $|\hat F-F|\le171\eta$ and $|\hat K-K|\le2060\eta$ before any physical-range clipping. These are conservative worst-case bounds.

**Error proof.** All $h_i$ errors are bounded by $9\eta/4$ by the product rule on $[0,1]$. The two partial derivatives of $r+k-2rk$ have magnitude at most one on this square, so each $L_i$ error is at most $45\eta/4$. Also $|t|\le\sqrt{k_1 k_2}\le\hat k_2+\eta$, which proves the first branch. For the others put $m=\min(k_2,k_3)>254\eta$. Then $|t|\le m+2\eta\le1.01m$.

In the second branch write $b=|\hat k_i-4\hat h_i|$. Subtracting the exact identity gives

```math
 b|\hat t-t|\le
 \left(\tfrac{45}{4}\hat k_i+9|t|+4|h_i|\,|t|/k_i\right)\eta.
```

Here $4|h_i|\le b+\hat k_i+9\eta$, $\hat k_i/b\le8$ and $\eta/\hat k_i<1/255$. The bound after division is less than $173\eta$ for positive $\eta$.

In the last branch $h_i\ge 7\hat k_i/32-9\eta/4\ge k_i/5$ for $i=2,3$. Hence $k_2\le25r_1r_3$ and $k_3\le25r_1r_2$. Each $r_i\ge m/25$. In particular the denominator is positive. With $H=\prod_i h_i$, $P=\prod_i r_i$ and $\alpha=\eta/m\le1/250$, we have
$$
 |h_2 h_3|/P=\sqrt{k_2 k_3/(r_2 r_3)}\le25r_1\le25.
$$
First perturb $h_2,h_3$, each by relative error at most $u=45\alpha/4$, and then perturb $h_1$ by absolute error. This gives

```math
 \frac{|\hat H-H|}{P}\le
   |t|(2u+u^2)+25(1+u)^2\,9\eta/4\le86\eta.
```

Also $\hat P/P$ lies between $(1-25\alpha)^3$ and $(1+25\alpha)^3$. Thus

```math
 |\hat t-t|\le
 \frac{86\eta+1.01m\,75\alpha}{(1-25\alpha)^3}\le222\eta .
```

This last estimate uses $|P/\hat P-1|\le(1-25\alpha)^{-3}-1$. The three cases establish the stated uniform bound.

## 5. What changes under drift?

The nonlinear estimator needs consistent moments of one triple. Fresh independent common rotations can erase that consistency. For a finite example take the two original triples of Section 3. Apply one common uniformly random proper signed permutation of the Pauli axes on their three outputs, independently each trial. The set has 24 rotations. Both targets remain unchanged in every trial.

To see why two bypasses fail, average any final effect over this group on the three active slots. It is invariant under the group separately on the active and bypass slots, because the original effect was invariant under simultaneous rotations. It stays real since reflecting the $Y$ axis normalizes this group. On three active slots the only invariants are identity, the three pair dots and the alternating triple
$$
 E_{123}=\sum_{a,b,c}\epsilon_{abc}\sigma_a^{(1)}\sigma_b^{(2)}\sigma_c^{(3)} .
$$
Indeed, the same half turns as in Section 2 leave only distinct axes at degree three, with signs fixed by proper axis permutations. On at most two bypass slots only identity and a pair dot can occur, both real. Thus the imaginary $E_{123}$ cannot occur in the real averaged effect. Contracting the initial operator against either bypass factor gives a real invariant on the active side. The three squared pair dots therefore determine every averaged probability. These agree for the two triples, including under adaptation with fresh independent trials.

With **three** bypasses, $E_{123}E_{456}$ is real. Expand the two alternating tensors as the determinant of Kronecker deltas. The resulting operator is the alternating sum over the six matchings from the active slots to the bypasses of products of three dots. Its pairing with itself gives $6\langle E_{123},E_{123}\rangle_V$ since $2^{-3}\mathrm{Tr}(E_{456}^2)=6$. For the cycle $R=S_{12}S_{23}$ one has $(R-R^\dagger)/(2i)=-E_{123}/4$ from the Pauli commutator. The R481 cycle trace identities thus give $\langle E_{123},E_{123}\rangle_V=T-K$.

Relabel the bypasses at both ends to fix the initial matching to $14|25|36$. The 36 pairings reduce to six, each repeated six times, cancelling the factor above. If the final matching pairs $i$ with $3+\pi(i)$, let $s_i,t_i'$ denote the initial and final raw signs at active slot $i$. Put $z_i=(2s_i-1)(2t_i'-1)$ and $V_3=\prod_i z_i$. Then
$$
 \mathbb E(T-K)=\sum_\pi\mathrm{sgn}(\pi)\mathbb E_\pi V_3 .
$$
Together with $T+K=-2+4\sum_i k_i$ from pair tests this gives both desired means, including for arbitrary independent triples from a common law. The six settings concern the difference alone.

## 6. A smaller range for the alternating readout

The raw $V_3$ can reach 729. Among estimators using **one shared real score** $f(s,t')$ in the same signed sum for all six settings, the least possible $\max |f|$ is $1280/17$, about 75.29. This is a bound on score range within that class. Trial variance, choice of different scores for each setting and estimators combining additional measurements are separate questions.

Put $V_2=z_1z_2+z_1z_3+z_2z_3$, $a=5V_3-3V_2$ and $C=1280/17$. Use

```math
 f=C\begin{cases}
    \mathrm{sgn}(a)&a\ne0,\\
    -11/15&a=0 .
    \end{cases}
```

If one chooses the final matching uniformly at random, a single trial contributes $6\mathrm{sgn}(\pi)f$. Its absolute value is at most $7680/17$.

**Proof of optimality.** Use a reference distribution $P_0$ with six independent signs, each positive with probability $3/4$. This is a basis for expanding functions of outcomes. It makes no physical independence assumption across the two measurements. Products of the six centered variables $2s_i-1,2t_i'-1$ on subsets form an orthogonal basis. In the physical pairing, terms with unequal initial and final active subsets vanish by Pauli support. A term with the same subset $I$ also requires $\pi(I)=I$ to match bypass support. Subsets of size zero or one cancel in the alternating sum by permuting two unused bypasses. Thus only the three terms $z_jz_k$ and the full term $V_3$ can contribute.

For any valid shared score, symmetrize by simultaneously permuting the three indices. This conjugates the matching and permutes the active triple, preserving validity for all triples and never increasing the maximum absolute value. The three degree-two coefficients then coincide. The signed sum from $V_2$ is

```math
 \sum_{j<k}\big(\mathrm{tr}(R_j)\mathrm{tr}(R_k)
                 -\mathrm{tr}(R_jR_k)\big).
```

For each selected pair only its two stabilizing matchings contribute. When the three rotations are all identity this sum is 18. When all are the same half turn it is $-6$. In both cases $T-K=6$. The required coefficients on $V_2,V_3$ must therefore be zero and one respectively. By orthogonality this is equivalent for a symmetric score to $\mathbb E_0(fV_2)=0$ and $\mathbb E_0(fV_3)=729$.

Under $P_0$ the three $z_i$ are independent with values $1,-3,9$ and probabilities $9/16,6/16,1/16$. Summing gives $\mathbb E_0|V_3-3V_2/5|=12393/1280$. Hence every symmetrized score has
$$
 729=\mathbb E_0[f(V_3-3V_2/5)]\le \max|f|\cdot12393/1280 .
$$
The proposed score meets both moment conditions exactly, including the six tied sign patterns. This proves the bound and its attainment.

## Checks and limits

[The script](fixed.py) verifies the two devices and the full small-register comparison tables by integer arithmetic. It checks all 64 sign patterns with rational arithmetic. An independent simulation builds 72 six-qubit projection tables and compares the bounded score to direct matrix traces. Further checks test the reconstruction, the alternating identity and 8,000 perturbed records using floating-point matrices. The analytical arguments above establish the general statements. No laboratory measurements are included. The result assumes ideal bypasses, exact swap projections, and no retained quantum apparatus joining separate trials. It does not set a universal reference requirement for more general experiments.
