# When do private records imply a shared system?

**Daniel John Murray · Bounded Observer · R352 · 29 December 2026 · Research draft**

[Typeset paper](Share.pdf) · [Programme](Overview.md) · [Four directions](Gate.md) · [Finite errors](Margin.md) · [Continuous dynamics](Pulse.md) · [Checks](Checks.md)

## 1. The cost of a second copy

Two experimenters can each send a signal and ask whether it came back. They can compare their notes. Neither has yet seen a signal from the other. When can their private results predict what that first exchange will show?

**Result.** Suppose a finite collection of return probabilities passes the tests below for the same real orthogonal gates on $n$ directions. Suppose the gates pass a symmetry check. Write $d$ for the dimension available to the whole apparatus. Then $d\ge n$. If $d<2n$, every launch uses the same active space. All probabilities of sending from one launch to another are fixed, for every word in the tested gates.

At $d=2n$ the conclusion can fail even given every private return for all time. A second copy fits exactly. The intermediate possibilities are described by a positive matrix whose rank counts how many copies are needed.

The experiment assumes repeatable operations and uses ideal probabilities. It needs neither a spatial drawing nor a continuum of times. The finite count of questions must be distinguished from the trials needed to estimate their answers.

## 2. What comes from the original law

Let $F$ be the programme's one-law functional on a monoid with involution. We use its finite representation theorem. There is a common complex matrix representation respecting products and adjoints with $`F(w)=\mathrm{Tr}\,U(w)`$ and $d=F(1)$. This is the ordinary trace. A normalized expectation of the identity would give no such count.

**Additional inputs.** Give $2\le m\le n$ repeatable launch and test operations $p_i=p_i^\ast=p_i^2$, with $F(p_i)=1$ and $F((p_jp_i)^\ast p_jp_i)=0$ for distinct names. Their matrices are orthogonal rank-one projections onto rays $q_i$. For each gate letter $s$ require

$$
F(s^\ast s)=F((s^\ast s)^2)=d .
$$

Then $U_s$ is unitary since the trace of $(U_s^\ast U_s-I)^2$ vanishes. Products use the same gates regardless of context. For a word $w$ the record is

$$
F((p_j w p_i)^\ast p_j w p_i)=|q_j^\ast U(w)q_i|^2 .
$$

Only $j=i$ is used for the local tests. The dimension or an adequate upper bound is global information. Any unobserved memory that influences later operations must be included. An unrestricted device free to change its response to each question lies outside these assumptions.

## 3. Build coordinates with a single detector

Fix launch $i$. Use real model vectors $e_k$ for $1\le k\le n$, the uniform vector $b=\sum_k e_k/\sqrt n$ and $h_{kl}=(e_k+e_l)/\sqrt2$ for $`k<l`$. Select preparation words $W_y$ for axes and $b$, and final words $L_x$ for axes and pairs. Require $W_{e_i}$ empty. Words may depend on the launch. Write products with the earliest operation on the right.

First check the returns of $L_xW_y$ against $(x^\top y)^2$. Call the actual prepared vectors $u_y=U(W_y)q_i$ and the actual test vectors $v_x=U(L_x)^\ast q_i$. These adjoints are used in the proof. The observer only runs the listed words forward.

Each axis returns with certainty to its own test and with zero probability to every other axis test. Thus the $u_{e_k}$ are orthonormal and the axis tests are those same rays. The probabilities for $b$ sum to one. Choose phases of the axes so $u_b$ is their uniform sum, normalized.

A pair test has squared overlaps $1/2$ with each of its axes. This uses its entire norm. Its squared overlap $2/n$ with $u_b$ attains the maximum, forcing equal phases. Thus one complex isometry $T_i$ takes every listed real vector to its corresponding physical ray. In particular $T_i e_i$ represents $q_i$.

## 4. Read a motion from the same detector

Now insert one gate $s$ between the words. For each preparation $y$ write $p_k$ and $p_{kl}$ for the returns using axis and pair tests. Form the real symmetric matrix

$$
M_{kk}=p_k,\qquad M_{kl}=M_{lk}=p_{kl}-(p_k+p_l)/2 .
$$

Require $M=zz^\top$ for a real unit vector $z$. Indeed the actual output has coordinates $w=T_i^\ast U_s T_i y$ up to phase, and $M$ is the real part of $ww^\ast$. Trace one exhausts the norm, so no amplitude escaped. Rank one forces both real and imaginary parts of $w$ to be multiples of $z$.

The axis outputs therefore give an orthogonal matrix $O$ up to individual column signs. Let $z_b$ be the output direction for $b$. Require each entry of $O^\top z_b$ to have modulus $1/\sqrt n$. Choose column signs so $R_s b=z_b$. By linearity the phases on all columns must now agree. For a unit scalar $c_{is}$,

$$
U_s T_i=c_{is}T_i R_s .
$$

Check that the same $R_s$ up to overall sign is obtained at every launch. The directions can be inferred from the data or tested against a candidate. The sign of an entire gate is immaterial. Each launch uses at most $n(n+1)^2/2$ probabilities per gate and the same number for the empty insertion.

## 5. When two frames must agree

**Symmetry check.** Require that the only complex matrices commuting with all $R_s$ are scalar matrices. This is a linear system with $n^2$ unknowns. Require also $`\mathrm{Tr}\,R_s\ne0`$ for each letter. It suffices that the traceful subset alone has scalar commutant.

Set $C=T_i^\ast T_j$. Unitarity of the physical gates gives

```math
R_s^\ast C R_s=c_{is}\overline{c_{js}}\,C.
```

Consequently $C^\ast C$ commutes with the gates. Either $C=0$ or $C^\ast C$ is a positive multiple of the identity and $C$ is invertible. In the latter case $R_s$ is similar to a phase times itself. Taking traces forces that phase to be one for every traceful letter. By the symmetry check, $C$ is scalar in both cases.

Write $T_i^\ast T_j=B_{ij} I$. The matrix $B$ is positive semidefinite with diagonal one, since it is the Gram matrix of the vectors $T_i e_1$. The Gram of all $mn$ frame columns, arranged by launch, is $B\otimes I_n$. Hence

```math
n\,\mathrm{rank}\,B\ \le\ d .
```

The dimension occupied by the union of their spans is exactly the left side. If $d<2n$, the rank is one. Its unit diagonal then gives $|B_{ij}|=1$ for every pair. All frames coincide up to individual overall phases.

## 6. The first exchange and the sharp boundary

For every word $w$, including ones never used to fit a gate, the probability from $i$ to $j$ is

```math
|q_j^\ast U(w)q_i|^2=|B_{ji}|^2\,|e_j^\top R(w)e_i|^2 .
```

All factors coming from the arbitrary phases of the chosen rays and gates have disappeared. Below the two-copy threshold the entire right side is determined. For a word carrying $e_i$ exactly to $e_j$, the very first exchange must succeed with probability one.

**Sharpness.** Start with any successful real reference schedule. Choose arbitrary unit vectors $a_i$ with Gram $B$ in $`r=\mathrm{rank}\,B`$ dimensions. Take

$$
q_i=a_i\otimes e_i,\qquad U_s=I_r\otimes R_s .
$$

Fill any spare dimensions with a decoupled unitary action. This realizes all the private data, with orthogonal launch rays, for every admissible $B$. At $d=2n$ keep the gates identical in two experiments. Use equal labels for all launches in one experiment. In the other assign orthogonal labels to two groups. Now all signal between the groups vanishes. Even the traces of all gate words agree.

Thus the rank bound is an exact cost, and a single measured transfer of known nonzero reference probability would reveal the squared label overlap of that pair. The global count by itself says nothing about which label was used when two copies fit.

## 7. A failure even with room for only one copy

The ordinary scalar commutant alone is insufficient. Here is an example with $n=d=4$. Identify the real axes in pairs with the real and imaginary coordinates of two complex numbers. Let $J$ be the real quarter turn in both pairs. Use real matrices of complex two-dimensional unitaries and add the real reflection $K$ that conjugates both coordinates. All act as four by four matrices on the physical complex space.

Choose finitely many of those unitaries for the frame words. This is possible since any real unit vector here is a unit vector in two complex coordinates and can be carried into any other by completing orthonormal bases. Include separate quarter turns of each pair and the swap of the pairs. Any complex matrix commuting with these turns and the swap is block diagonal with identical blocks of the form $aI+bJ_2$, where $J_2$ is the planar quarter turn. Commuting also with $K$ forces $b=0$.

Yet $J$ commutes with the rotations and anticommutes with $K$. Replace a launch on axis three by $J e_3=e_4$ while keeping the other launch on axis one. The two launches remain orthogonal. Every private probability is preserved because moving $J$ through a word produces at most an overall sign. The swap used to carry the first launch exactly to the second. Now its probability is zero.

Here $K$ has zero trace. The traceful gates still admit $J$ in their commutant. This is why the symmetry check includes information about phases.

## 8. What this settles for the programme

Four axes suffice for an explicit example. Use rotations by $\pi/4$ in each neighbouring coordinate plane. Repeated forward turns supply axes, pair sums and the uniform state. With total dimension four through seven, the private tests fix all transfers. In dimension eight the first transfer can range continuously from zero to one.

A connected ordinary network of the preceding study, with $m\ge2$ bonds and $v$ sites, has active dimension $n=m+v-1$. Under its continuous controls, suitable words exist for the tests here. The companion proofs give that link and a different route that uses a pooled arrival reading when capacity is unknown.

**Limit.** A bounded observer who only knows the apparatus is finite has no numerical upper bound. The test also uses a common action of the instructions. Deriving a natural supply of these operations and an accessible capacity bound remains open. Neither spatial dimension nor the existence of experience is inferred.

**Context.** The programme uses the finite representation theorem in InsideKernel.Law. This study draws on [quantum system identification](https://arxiv.org/abs/1104.0583), [overlap certification](https://arxiv.org/abs/2003.01032), [prepare-and-measure tests](https://arxiv.org/abs/2306.00730) and [certification of memory-bounded quantum computers](https://arxiv.org/abs/2411.04215). The specific question here is joint identification across separate return experiments with spare dimensions. No priority or laboratory claim is made.
