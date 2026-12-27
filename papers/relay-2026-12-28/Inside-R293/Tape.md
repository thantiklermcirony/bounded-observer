# How much memory does a private qubit reader need?

Daniel John Murray · Bounded Observer · R293 · 27 December 2026 UTC

[Guide](README.md) · [Mixed preparations](Rank.md) · [Reversal](Clock.md)

An observer makes two compulsory readings, returns both qubits and keeps a record of the settings and answers. How many distinct private states does the best reader need? **Exactly 28** if the first answer can guide the second setting. Fixing the settings in advance costs 36. Keeping only the latest setting and answer costs 24 if the previous record remains coherent and uncopied.

The distinction matters in a finite room. All three readers can have precisely the same effect on the returned signals. What differs is how much of the observer's own history can still be read.

## The task and the counts

At each of $L$ contacts, perform a binary rank-one Lüders measurement on the arriving qubit. Only that qubit goes back. A setting is an unoriented axis on the Bloch sphere. Its two answers select the two opposite rays. Settings may use private classical choices and previous answers. The device can retain every return.

For a test, the device sends a product of pure qubits, then asks if **every** return passes the projector onto its input ray. Without the readings it would pass with certainty. We require pass probability at least $(2/3)^L$ on each of the finite test inputs specified below. This is the guarantee from [Mixed preparations](Rank.md) with Schmidt number one on the untouched trajectory. We will also derive optimality directly for this family.

Count a pure, initially independent controller with all its randomness, blank storage and purifications included. It cannot discard a system or access a returned signal again. A readable label has an orthogonal record space. A coherent realization must give the stipulated instrument on arbitrary inputs, including the conditional returned states when the labels are read. An extra label appended to an unrelated channel would not suffice.

| Private information available after $L$ contacts | Private dimension |
| --- | ---: |
| Averaged channel alone | $4^L$ exactly |
| Current setting and answer at each contact, with earlier records available for coherent compression | $6\cdot4^{L-1}$ exactly |
| Every setting and answer retained, settings fixed before the inputs arrive | $6^L$ exactly |
| Every setting and answer retained, adaptive settings | Between $6\cdot4^{L-1}$ and $2\cdot4^L-2^L$ |
| Every setting and answer retained, adaptive, $L=2$ | $28$ exactly |

The first line prices only the visible averaged action. Its implementation need not produce an actual measurement record. The counts exclude clock phases, signal, source and final pass detector. We count clock and signal explicitly in the autonomous examples below. The general adaptive optimum beyond two contacts remains open here.

## Fourteen rays force the averaged channel

Write $P_x=(I+x\cdot\sigma)/2$ for a pure qubit projector, with $\sigma$ the three Pauli matrices. Use the six signed coordinate directions and the eight cube vertices $(\pm1,\pm1,\pm1)/\sqrt3$ as test vectors $v$. Give the axes total weight $2/5$ and the cube total weight $3/5$, uniformly within each set. Choose the test vectors independently at successive contacts. Direct summation gives

$$
\mathbb E[vv^\top]=I_3/3,\qquad
\mathbb E[v_i^4]=1/5,\qquad
\mathbb E[v_i^2v_j^2]=1/15\quad(i\ne j).
$$

Moments with an odd power of any coordinate vanish. These weights are for the proof. Every one of the $14^L$ product inputs has positive weight.

As a reference, sample the reader's histories on independent maximally mixed inputs. Conditional on the setting, either sign then has probability $1/2$. Include the policy's choice probabilities in this history law. Write $x_i$ for the signed vector selected by answer $i$ along a history. On input $v$, the outcome probability is $(1+x\cdot v)/2$, and conditional on that outcome the subsequent pass probability is the same. Dividing their product by the reference mass $1/2$ gives

$$
f_x(v)=\frac{(1+x\cdot v)^2}{2},\qquad
F(v_1,\ldots,v_L)=\mathbb E_{\rm history}\prod_{i=1}^L f_{x_i}(v_i).
$$

Here $F$ is the probability of passing every test. The history formula allows feedback because the policy uses the same conditional choice probabilities on a given history under either input law.

For every $x$, $\mathbb E_v f_x(v)=2/3$. Thus the weighted average of $F$ is always $(2/3)^L$. Attaining this as a lower bound forces equality on every test. Independently choosing a uniform Pauli axis at each contact attains equality by averaging the two signs and the three axes.

To see what this fixes, use a normalized Choi state, the joint state of all returns and their reference halves when normalized Bell pairs are supplied. This is a way of representing a channel. The tests above use only product inputs. In the orthonormal operator basis $I,X,Y,Z$ divided by $\sqrt2$, the normalized Choi state for a selected projector is

```math
C(x)=\frac12
\begin{pmatrix}1&x^\top\\x&xx^\top\end{pmatrix}.
```

A complete policy history applies the tensor product of its selected projectors with the appropriate classical weight. Hence the Choi state $J$ with records ignored is the history mean of $\bigotimes_i C(x_i)$. This representation keeps the input and output factors of each contact in order.

Define

```math
K(v)=
\begin{pmatrix}
3/4 & 3v^\top/2\\
3v/2 & I_3/4+(15/2)(vv^\top-I_3/3)
\end{pmatrix}.
```

The displayed second and fourth moments give $\mathbb E_v[f_x(v)K(v)]=C(x)$. Taking products reconstructs the channel directly from the finite test probabilities,

$$
J=\mathbb E_{v_1,\ldots,v_L}
\left[F(v_1,\ldots,v_L)\bigotimes_i K(v_i)\right].
$$

Since $F$ is constant for an optimal reader, we obtain

$$
J=\Omega^{\otimes L},\qquad
\Omega=\mathrm{diag}(1/2,1/6,1/6,1/6).
$$

This reconstruction uses the form of the allowed projective instruments. It does not hold for arbitrary channels tested on the same rays.

There is a conservative stability check. On the two directions transverse to $v$, $K$ has eigenvalue $-9/4$. Its remaining two eigenvalues are $3\pm3\sqrt{13}/4$, so $`\|K\|_{\rm op}<6`$. If every $F$ is at least $(2/3)^L-\epsilon$, the average absolute deviation from its fixed mean is at most $2\epsilon$. Consequently

```math
\|J-\Omega^{\otimes L}\|_{\rm op}\le 2\epsilon\,6^L .
```

For $\epsilon<1/(2\cdot36^L)$ this still forces full rank, since the least eigenvalue of $\Omega^{\otimes L}$ is $6^{-L}$. This estimate protects the averaged rank only. The exact label counts below use exact population probabilities.

## Three memory costs

**Averaged action.** The controller purifies $J$ on the Bell input, so its dimension is at least the Schmidt rank $4^L$. One blank four-level cell per slot attains the bound using the four Kraus operators $I/\sqrt2$, $X/\sqrt6$, $Y/\sqrt6$, $Z/\sqrt6$.

**Latest setting and answer.** For each distinguishable last axis $a$, let $Z_a$ be the subnormalized Choi mixture of the prefixes selecting it. Its trace is the probability of selecting $a$ in the reference experiment. The two labeled Choi blocks are

$$
\tfrac12 Z_a\otimes C(a),\qquad \tfrac12 Z_a\otimes C(-a).
$$

Both signs have equal weight on the fresh Bell input. Their orthogonal record spaces must separately purify these blocks. Thus the private dimension is at least $`2\sum_a\mathrm{rank}\,Z_a`$. Restrict the last factor of $J$ to the three-dimensional traceless Pauli subspace. Its rank there is $3\cdot4^{L-1}$. Each axis contributes $Z_a\otimes aa^\top/2$, of rank $`\mathrm{rank}\,Z_a`$. Rank subadditivity proves the lower bound $6\cdot4^{L-1}$.

For attainment use a six-state head with labels $(a,s)$ for a Pauli axis and a sign. From a blank head the reader implements

$$
|\psi\rangle\longmapsto
\frac1{\sqrt3}\sum_{a,s}|a,s\rangle P_{sa}|\psi\rangle .
$$

The head is readable at this boundary. While no one has copied or dephased it, its support lies in the span of four orthonormal vectors

$$
u_0=\frac1{\sqrt6}\sum_{a,s}|a,s\rangle,\qquad
u_a=\frac{|a,+\rangle-|a,-\rangle}{\sqrt2}.
$$

Expanding in this basis gives exactly the four Kraus operators above. Before the next contact, map $u_j\otimes|\mathrm{blank}\rangle$ to $|\mathrm{head\ zero}\rangle\otimes|j\rangle$ on a counted four-level cell. This is an isometry on the occupied subspace and extends to a unitary. Repeat with the same head and $L-1$ cells. If the earlier record has been copied, the copy or its environment must be included and this compression need not work.

**Complete history with prechosen settings.** Restrict every factor of $J$ to its traceless subspace. The result has rank $3^L$. Each fixed schedule contributes rank one there, because opposite answers project onto the same axis. At least $3^L$ different schedules are required. For each one all $2^L$ answer strings occur on Bell inputs. Orthogonal records for all of them cost at least $6^L$ states. Independent Pauli settings prepared coherently before any input, with one outcome bit per contact, attain this count.

## Exactly 28 for two adaptive contacts

The first axis can be chosen privately, and the second can depend on the first sign. Write $p_a$ for the probability of the first unoriented axis $a$. For each signed first outcome $x=\pm a$, write $p_{xb}$ for $p_a$ times the conditional probability of selecting second axis $b$ after $x$. Then $\sum_b p_{xb}=p_a$ for either sign. We have summed over any private seeds giving the same visible history. The reference probability of a full history with specified second sign is $p_{xb}/4$.

Restrict the second Choi factor to the traceless subspace and conjugate by $\Omega^{-1/2}$ on the first factor and $\sqrt6 I_3$ on the second. The resulting identity is

```math
I_{12}=\sum_x u(x)u(x)^\top\otimes B_x,\qquad
u(x)=\tfrac12(1,\sqrt3\,x)^\top,\qquad
B_x=6\sum_b p_{xb}bb^\top .
```

In particular, $u(x)$ is a unit vector, $B_x$ is positive semidefinite and $`\mathrm{tr}\,B_a=\mathrm{tr}\,B_{-a}=6p_a`$. Put $`R=\sum_x\mathrm{rank}\, B_x`$. Each rank requires at least that many distinct second axes after the given first outcome. Each such axis has two possible answers. Therefore complete records require at least $2R$ states.

Diagonalize every $B_x$ on its support. For an eigenpair $(\lambda,v)$ use the column $`\sqrt\lambda\,u(x)\otimes v`$. The resulting $12$ by $R$ matrix $T$ satisfies $TT^\top=I_{12}$, so $R\ge12$. The columns belonging to one $x$ are mutually orthogonal.

**Why $R=13$ fails.** Then $I_{13}-T^\top T$ is a rank-one orthogonal projection. Its principal block for any $x$ is diagonal with entries $1-\lambda$. At most one entry in that block is nonzero and each is strictly below one because only positive eigenvalues were used. Hence

```math
0\le \mathrm{rank}\, B_x-\mathrm{tr}\, B_x<1 .
```

Equal antipodal traces force equal antipodal ranks by taking ceilings. The sum $R$ would be even.

**Why $R=12$ fails.** All columns are now orthonormal. For every occupied first axis, $u(a)^\top u(-a)=-1/2$. The ranges of $B_a$ and $B_{-a}$ must therefore be orthogonal. They have the same positive rank since all positive eigenvalues are one and their traces agree. In three dimensions both ranks must be one. There must be six first axes.

For any distinct pair of these axes, the two associated two-dimensional spans of second directions cannot be orthogonal in three dimensions. Some choice of signs thus gives nonorthogonal second directions. The corresponding first vectors $u(x),u(y)$ must be orthogonal, which gives $x\cdot y=-1/3$. Consequently the six unoriented first axes have squared pairwise dot products $1/9$. For their $3$ by $6$ matrix $A$ this would imply

```math
\mathrm{tr}((AA^\top)^2)=6+30/9
<36/3=\frac{(\mathrm{tr}\,AA^\top)^2}{3},
```

contradicting Cauchy–Schwarz on the three eigenvalues. Thus $R\ge14$ and at least 28 records are necessary.

**A reader with 28 records.** Let $T_4$ consist of the four normalized sign triples with an even number of minus signs. For each $a\in T_4$ choose its axis with probability $1/6$. After answer $+a$ use the $X$ axis, and after $-a$ use $Y$. Also choose each of the three Pauli axes as first setting with probability $1/9$, using $Z$ next for either answer. The probabilities sum to one. There are seven first settings, two answers each and a deterministic second setting with two answers.

Conditional on using $X$ next, the first signed vector is uniform on $T_4$ in the reference experiment. For $Y$ it is uniform on $-T_4$. For $Z$ it is uniform on the six signed coordinate axes. Each group has zero first moment and second moment $I_3/3$, so its mean $C(x)$ is $\Omega$. The three next settings are equally likely. Hence $J=\Omega\otimes\Omega$, which gives the required pass probability for every product test. The construction also supplies all 28 distinct labeled maps.

## An adaptive construction for any length

A plan specifies a deterministic axis at each node of the answer tree. Draw one weighted plan privately, then use feedback within it. At length one use the three Pauli plans of weight $1/3$. Suppose the weighted mean Choi state of the length-$`L`$ plans is $\Omega^{\otimes L}$. Prepend a reading by the following rule.

* Pair plans of equal weight $w$. Replace each pair by four plans of weight $w/2$, one for each first direction in $T_4$. The positive answer selects the first old plan and the negative answer the second. Averaging each sign group contributes $w\Omega$ tensored with the corresponding old plan's Choi state.
* For each unpaired plan of weight $w$, prepend each of the three Pauli settings at weight $w/3$, continuing with the old plan on either sign. Their combined contribution is $w\Omega$ tensored with that plan's Choi state.

This gives $\Omega^{\otimes(L+1)}$. Initially just one weight class has odd size. Pairing adds multiples of four to the new classes, and the one unpaired plan adds three to a single class. This leaves exactly one odd class even if weights coincide. The number of plans therefore satisfies

$$
t_1=3,\qquad t_{L+1}=2t_L+1,\qquad t_L=2^{L+1}-1 .
$$

An orthogonal plan label and $L$ answer bits determine every setting and outcome. They cost $2^Lt_L=2\cdot4^L-2^L$ states. At each contact a unitary controlled by the plan and preceding bits writes the next answer into a blank bit and leaves the earlier records unchanged. The bound is constructive and need not be minimal for $L>2$.

## What returns after a tick sequence

Give the controller a separate cyclic clock with $L$ orthogonal phases and equal capacity at each phase. If $V_t$ is the required unitary on the private memory and port at step $t$, a single fixed discrete tick is

$$
W=\sum_{t=0}^{L-1}|t+1\bmod L\rangle\langle t|\otimes V_t .
$$

It returns the clock after $L$ contacts. This clock requirement multiplies the private dimension by $L$, and one active qubit port adds a factor of two. No restriction on the range or width of a continuous generator is used here.

[control.py](control.py) tests the reconstruction on the 196 two-qubit products for both a uniform policy and a deliberately suboptimal adaptive one. It applies the same $96$-dimensional tick twice with a $24$-state private controller, two phases and one active signal port. The returned Choi state has rank 16 and each of the six latest-label blocks has rank four.

[tape.py](tape.py) holds **both** signal qubits inside the reader example. Its dimension is $2\cdot28\cdot4=224$. The first map writes the first setting and answer, reserving the second bit. The second map reads that prefix and writes the last answer. Swapping the two signals after each contact brings them back to their initial order. The script checks all 28 maps, the rank-16 average and pass probability $4/9$ for all 196 products. The source program and final pass detector are outside this 224-dimensional count. The general plan counts are checked through $L=12$. The dimension lower bounds are paper arguments.

Returning the phase leaves the tape occupied. If the controller must return to a pure blank without reaccess to signals or references, an initially pure destination for the discarded information needs dimension at least $4^L$ by the same Bell rank argument. That suffices when only the averaged action is to survive and all unused records are still coherent. For $B$ independent blocks the corresponding rank is $4^{LB}$. Retaining external copies changes which systems must be counted. No unlimited clean reset follows from the clock cycle.
