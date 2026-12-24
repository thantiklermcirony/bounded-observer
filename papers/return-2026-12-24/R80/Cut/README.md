# R80 · What can cross between two measurements?

There are two separate costs. A **single gate between the idler labs** can reveal all 20 real coordinates of a three-qubit charge-invariant effect across repeated trials. A **single qubit between the measuring stages** can still fail to implement that effect. Two measured numbers suffice to witness the failure.

[Explore the numbers](../Demo/index.html) · [Device protocol](../Device/README.md) · [Lean proof](Cut.lean) · [Axiom log](Lean-log.txt) · [Python checks](check.py) · [Recorded output](results.txt)

Everything here assumes finite quantum systems, exact excitation-number symmetry, equal unit gaps, trusted preparation and analysis, and a fixed device on repeated trials. No cosmological dynamics or physical experiment is inferred.

## Reading out an invariant effect

Prepare $N$ independent signal–idler pairs in $(|01\rangle+|10\rangle)/\sqrt{2}$. Send the signals to the device. Keep the idlers isolated from the device and analyse them after its outcomes are settled. The signals alone are maximally mixed. If outcome $y$ has effect $E_y$, the **unnormalized** idler state is

$$
\sigma_y=2^{-N}X^{\otimes N}E_y^T X^{\otimes N}.
$$

Indeed, the joint ket is $2^{-N/2}\sum_x|x\rangle|\bar x\rangle$ with every bit complemented in $\bar x$. Taking the signal trace gives the formula and $`\mathrm{tr}\,\sigma_y=\Pr(y)`$. The transpose and complement preserve the absolute local charge differences. For an invariant effect, only entries between words of equal total charge can occur.

### Cost of a matrix element

Split the idlers into $L$ left and $R$ right qubits, $N=L+R$. Allow arbitrary local operations preserving the respective total charges, local fixed-charge ancillas, local invariant readout, and classical combination of the records. A charged ancillary output must be included in its lab's charge accounting. Allow at most $k$ contacts per branch. Each contact acts on one qubit in each lab and preserves their sum. No other quantum link or preloaded coherence between distinct local charge sectors is available. The budget is per trial, with fresh inputs and no coherent storage across trials.

For words $a,b$ of equal total charge let $d=|q_L(a)-q_L(b)|$. The minimum number of contacts needed to access their entry is

$$
k_{\min}=\left\lceil d/2\right\rceil.
$$

**Lower bound.** Call a map width $h$ if an entry can be nonzero only when its input and output left charges differ by at most $h$. Local gates have width zero. A contact changes the left occupation on just one qubit, giving width one. Widths add as upper bounds under multiplication by the triangle inequality, and the adjoint preserves width. For each branch the map $A$ has width at most $k$. An invariant final effect $P$ has width zero, so $A^\dagger P A$ has width at most $2k$. Branch sums preserve this bound. Appending fixed local charge shifts both input labels equally. Discarded local systems can be retained with identity readout. Thus every accessible effect vanishes at distance greater than $2k$.

**Construction.** Order the two paths so $a$ has more left charge. For $d>0$, some left site is occupied only in $a$ and some right site only in $b$. On those sites the two paths read 10 and 01. When $d\ge2$, a full swap decreases the difference by two. Repeat. At gap one use a balanced gate on 10 and 01 with first row $(1,1)/\sqrt2$ and second row $(1,-1)/\sqrt2$, leaving 00 and 11 fixed. Select output 10. Both surviving paths now have the same local charges and the product of their contact amplitudes is $1/2$. At gap zero no such gate is needed.

In each lab project onto the normalized sum of the two remaining local words, using the single word if they agree. These projectors preserve local charge and give a nonzero joint overlap. The selection probability is included in the joint observation. There is no renormalization on success.

**Isolating the entry.** A nonzero overlap by itself could mix many entries. Before routing, vary diagonal phases independently on each of the two designated local words in each lab. Sampling each phase at the three cube roots of unity separates frequencies $-1,0,1$. Fourier averaging with the conjugate of the target phase factor extracts exactly its ordered matrix element times its known nonzero overlap. When the two local words differ, both labels must be tagged to eliminate other partners. When they coincide on one side, $d=0$, no contact is used and that side projects onto the common word. A diagonal entry needs only occupation readout. The real and imaginary parts are obtained from real linear combinations of the same measured probabilities.

### Counting independent coordinates

For signed left displacement $m$, the number of ordered pairs of left words equals $\binom{2L}{L+m}$. Concatenate the first left word with the complement of the second. Its weight is $L+m$ and the map is bijective. Equal total charge requires right displacement $-m$, giving $\binom{2R}{R-m}=\binom{2R}{R+m}$. Each diagonal term counts once, each conjugate pair contributes two real coordinates. Thus the real dimension accessible for one unconstrained invariant Hermitian effect is

$$
D(L,R,k)=\sum_{|m|\le 2k}\binom{2L}{L+m}\binom{2R}{R+m}.
$$

Out-of-range binomials vanish. Summing all displacements gives $\binom{2N}{N}$ by the same concatenation on whole words. Full access costs $\lceil\min(L,R)/2\rceil$ contacts per trial. For $(L,R)=(2,1)$ the contributions are $4,12,4$, so the count rises from 12 to 20 after one contact. This is a span across settings. A binary effect can vary in all these directions around $I/2$.

## What must pass between the stages?

Order the three signals as $S_1,R,S_2$ and write $U=(S_1,R)$. Here $R$ names the reference qubit. The first stage is a channel $\Phi$ from $U$ to one qubit $Q$ with nondegenerate energies 0 and 1. The second stage acts on $(Q,S_2)$ with a binary invariant effect $0\le F\le I$. Its overall plus effect is $`E_+=(\Phi^*\otimes{\rm id})(F)`$. The first stage may discard a private environment. No message, retained first-stage readout, shared side system, or other route informs the second stage. Only the second outcome is scored. This architecture is a hypothesis tested by the witness.

Define signed contrasts

```math
u=2\mathrm{Re}\, E_+[001,010],\qquad v=2\mathrm{Re}\, E_+[011,110].
```

### The unit disk is necessary

Write an isometry for $\Phi$ as $V|x\rangle=|0\rangle|a_x\rangle+|1\rangle|b_x\rangle$, where $`\|a_x\|^2+\|b_x\|^2=1`$. Put $`P=\|b_{01}\|^2=\Pr(Q=1\mid U=01)`$. Invariance permits just one element $f=F[01,10]$ that lowers the second signal from 1 to 0 in the column index. Since $2F-I$ has operator norm at most one, $|f|\le1/2$. Contracting the environment gives

$$
E_+[001,010]=f\langle a_{00}|b_{01}\rangle,\qquad
E_+[011,110]=f\langle a_{01}|b_{11}\rangle.
$$

By Cauchy–Schwarz, $|u|\le\sqrt{P}$ and $|v|\le\sqrt{1-P}$. Consequently **$u^2+v^2\le1$**. This holds regardless of the other entries. It survives input-independent classical mixtures by convexity. The common positive contrast cannot exceed $1/\sqrt2$.

### Sufficiency for a specified family

Let $E(u,v)$ have every diagonal entry $1/2$, just the displayed two real off-diagonals $u/2,v/2$ and their transposes, and zeros elsewhere. Its two disjoint $2\times2$ blocks give valid effects exactly for $|u|,|v|\le1$. The second outcome is $I-E(u,v)$.

For every signed pair in the unit disk, take orthonormal environment states $`e_0,e_1,e'_1,e''_1`$ carrying the energies indicated by their subscripts. The following map preserves charge and inner products.

```math
\begin{aligned}
|00\rangle &\mapsto |0,e_0\rangle,\\
|01\rangle &\mapsto u|1,e_0\rangle+v|0,e_1\rangle+
\sqrt{1-u^2-v^2}|0,e'_1\rangle,\\
|10\rangle &\mapsto |0,e''_1\rangle,\\
|11\rangle &\mapsto |1,e_1\rangle.
\end{aligned}
```

At the second stage take $F=I/2+(|01\rangle\langle10|+|10\rangle\langle01|)/2$. This measures the balanced superposition in the single-excitation sector and gives a fair coin elsewhere. The diagonal term pulls back to $I/2$. The two matching environment labels across different carrier levels are exactly $e_0,e_1$, producing the two required couplings. Hence the entire effect is realized. At $u=v=1/\sqrt2$ both qubit bounds are tight. The disk characterizes this family exactly. It does not characterize the realizability of arbitrary effects with other entries.

A three-level ladder realizes $(1,1)$. Map $00,01,11$ respectively to $|0,e_0\rangle,|1,e_0\rangle,|2,e_0\rangle$ and $10$ to $|0,e_1\rangle$. In the second effect add balanced couplings between $|j,1\rangle$ and $|j+1,0\rangle$ for $j=0,1$, each with coefficient $1/2$ and its adjoint, on top of $I/2$. The two blocks are disjoint. This saturates both contrasts because the intermediate level can connect in either direction. A violation rules out the stated qubit architecture. A side channel or failed symmetry assumption could also explain such a violation.

### Exact distance from every qubit implementation

For a binary target and competitor let $\Delta$ be the difference of plus effects. Worst-input total variation equals $`\sup_\rho|\mathrm{tr}(\rho\Delta)|=\|\Delta\|_{\rm op}`$. For invariant effects, a maximizing eigenstate can be taken in a single charge sector. On the two opposite equal superpositions for each edge, subtract the two expectation errors. This cancels any diagonal offset and gives the contrast error. The larger absolute error must therefore be at least half that mismatch.

For a target $E(u,v)$ and any qubit competitor with contrasts $(x,y)$ the lower bound is $\max(|u-x|,|v-y|)/2$. It is attained by $E(x,y)$ for every point in the disk because the difference has only two off-diagonal blocks. Thus the best error is half the distance to the disk in the maximum norm. With $a=|u|, b=|v|$ this distance is zero inside the disk. Outside the disk it is

$$
\delta=\frac{a+b-\sqrt{2-(a-b)^2}}{2}.
$$

Indeed, the point of smallest Euclidean norm in a square of radius $\delta$ around the target reduces each magnitude by $\delta$, clipped at zero. First contact with the disk occurs by $\delta=\min(a,b)$ since $a,b\le1$. Solving $(a-\delta)^2+(b-\delta)^2=1$ gives the formula. In particular the best qubit fit to $(1,1)$ is $(1/\sqrt2,1/\sqrt2)$ and the unavoidable worst-input error is **$(1-1/\sqrt2)/2\approx0.14644661$**.

### Measuring the witness without preparing a signal phase

For either ordered edge $(i,j)$ test the complemented idler superpositions $(|\bar i\rangle\pm|\bar j\rangle)/\sqrt2$. Write $p_\pm$ for the **joint** probability of device outcome plus and the indicated idler projection. These idler words have equal total charge. From the unnormalized state above,

```math
p_\pm=\frac{E_+[i,i]+E_+[j,j]\ \pm\ 2\mathrm{Re}\,E_+[i,j]}{16},
\qquad 8(p_+-p_-)=2\mathrm{Re}\,E_+[i,j].
```

For the specified family the probabilities are $(1\pm u)/16$ and $(1\pm v)/16$. If conditional idler frequencies are used, multiply them first by the measured device-plus frequency. The ideal contrast test needs one idler contact per setting across the $2|1$ split. At gap one the balanced gate on the differing bits, with the third bit checked, directly measures the two projectors. Experimental use would also require uncertainty bounds and checks on leakage, isolation and calibration.

## What is checked

[Cut.lean](Cut.lean) proves the complex matrix bound under the stated width hypotheses, branch sums, fixed-charge pullback, and the optimal contact budget in a finite-set model of the two paths. It also verifies local test normalization, balanced-gate scalar identities, the numerical count from the window formula, and the scalar disk and symmetry results given nonnegative magnitude bounds. The circuit interpretation of the paths, phase isolation, general counting bijection, channel argument, explicit dilations, and distance proof are given above. The Lean file does not identify its two representations by a circuit semantics theorem.

Run **python check.py** with Python 3.10 or newer and NumPy. It enumerates all equal-charge word pairs through eight qubits, tests actual phase scans on the $2|1$ and $2|2$ cuts, samples complex invariant channels and effects with a fixed seed, and checks signed constructions, readout factors and distances. The [output](results.txt) records model calculations. Run **lean -DwarningAsError=true Cut.lean** with Mathlib available as in the project environment. The [36 axiom reports](Lean-log.txt) were obtained with Lean 4.37.0-rc2.
