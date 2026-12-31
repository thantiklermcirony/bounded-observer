# What can two carriers tell us about every possible history?

**Daniel John Murray · Bounded Observer R484 · 31 December 2026 · Local research draft**

[Overview](../Where-we-stand-R484.md) · [Interactive example](Memory.html) · [Exact tests](reader.py) · [Results](reader.txt) · [Proof boundary](Kernels.md) · [Study guide](README.md)

A physicist is handed a box with several buttons. Each button moves a carrier reversibly. The physicist can compare two carriers by measuring the sign of their swap. There is no calibrated direction in the box. Can this observer determine how large a quantum state could survive **any** unreported sequence of button presses?

**Theorem.** For fixed repeatable motions on a known finite dimension $D\ge2$, two carriers simultaneously suffice to reconstruct the complete list of moving dimensions and repetition counts from exact experimental means. Only forward calls are needed. One carrier alone with these resources gives no information about the motions. For a protected qubit, the test recovers exactly the average response of the three-link experiment of [R483](../Draft-R483/Calibration.md) under independent complete averaging. In this model a positive response also characterizes when observers with enough carriers can preserve a Bell violation through independent hidden histories.

## 1. What the observer is given

The [return law](../Draft-R483/Kernels.md) imposes positivity on exchanges of histories in a monoid with reversal. Its representation theorem supplies finite complex matrices with the specified traces. A reversible history whose reverse is its inverse then acts unitarily. The identity return is $D$. We add the following operational premises.

* A fixed finite list of these unitaries is selectable on individual carriers, up to arbitrary global phases. A call does not change subsequent calls. Empty histories and ideal storage are available. Parallel carriers have tensor product actions.
* The reader has freshly and independently mixed states $I/D$, the projectors $(I\pm S)/2$ of physical swap $S$ with Lüders state update, discarding, classical records, and random choices. No known state pointing along an internal axis is supplied. A signed mean always means postprocessing real experimental records.
* Exact probabilities are mathematical inputs for reconstruction. A finite list of probabilities can require arbitrarily many shots to learn accurately. Section 6 gives a finite-precision alternative for one direction of inference.

Let the algebra spanned by all forward words be $\mathcal A$. In finite dimension each inverse is a polynomial in its generator. Thus this is a unital star algebra. The usual block decomposition gives

$$
 \mathcal H=\bigoplus_i A_i\otimes B_i,\qquad
 \mathcal A=\bigoplus_i M_{n_i}(\mathbb C)\otimes I_{m_i},\qquad
 \mathcal A'=\bigoplus_i I_{n_i}\otimes M_{m_i}(\mathbb C),
 \qquad D=\sum_i n_i m_i.
$$

Here $n_i=\dim A_i$ moves and $m_i=\dim B_i$ counts copies on which the action is identical. Distinct indexed sectors can have identical dimensions. We recover the multiset of pairs, including repetitions. In [the R481 storage task](../Draft-R481/Capacity.md), a single unrestricted encoder and decoder must protect a state against every possible hidden word, without side information or a bypass. The largest quantum dimension is $\max_i m_i$. For a choice among distinct labels, each carrying a quantum state of size $k$, the maximum number of labels is $\sum_i\lfloor m_i/k\rfloor$. For background see [Holbrook, Kribs and Laflamme on fixed points](https://arxiv.org/abs/quant-ph/0402056) and [Kribs, Laflamme and Poulin on operator quantum error correction](https://arxiv.org/abs/quant-ph/0412076).

### The obstacle in four dimensions

In [the counterexample](Every-pair.md), the two buttons are either $Z\otimes I,I\otimes Z$ or $Z\otimes I,X\otimes I$ with $Z$ a sign flip and $X$ a bit flip. For every pair of words $u,v$, including arbitrarily long ones, $|\mathrm{Tr}(U_u^\dagger U_v)|^2$ agrees across the devices. Even all cyclic products of trace overlaps agree. Both commutants have dimension four. The first device can store four different classical labels. The second can store an arbitrary qubit. The point is **which operations the four dimensions of fixed matrices support**. Diagonal matrices and a full two by two matrix algebra differ precisely there.

## 2. A finite average built from forward calls

Choose an independent random letter at each step, giving every generator positive probability. Identity is optional. Write
$$
 M(X)=\sum_j p_j U_j X U_j^\dagger .
$$
On the $D^2$-dimensional matrix space use the Hilbert–Schmidt inner product. The fixed space is $\mathcal A'$ since

```math
 \sum_j p_j\|U_j X U_j^\dagger-X\|_2^2
   =2\|X\|_2^2-2\mathrm{Re}\,\langle X,M X\rangle .
```

Each conjugation fixes this space pointwise and preserves the orthogonal complement. Let $P$ be the orthogonal projection onto it. Its block formula is

```math
 P(X)_{ij}=\delta_{ij}\frac{I_{A_i}}{n_i}\otimes
           \mathrm{Tr}_{A_i} X_{ii}.
```

This follows by pairing with every matrix of the commutant. It is also the average over the compact group closure of the word action. The observer need never identify this group.

Start two fresh mixed carriers and measure the swap sign. Move the first by a random word of length $r$, then measure the swap sign again. The product mean is $`\mathbb E|\mathrm{Tr}\,U_w|^2/D^2`$ by the swap trace identity. Multiplying by $D^2$ gives $`p'_r=\mathrm{Tr}_{\rm matrix\ space}(M^r)`$ because the trace of conjugation by $U$ is $`|\mathrm{Tr}\,U|^2`$. From $r=1,\ldots,D^2$ reconstruct the monic characteristic polynomial in descending coefficients via Newton's recursion

```math
 a_0=1,\qquad a_k=-\frac1k\sum_{r=1}^k a_{k-r}p'_r.
```

Remove all factors $(x-1)$, leaving $q(x)$. Exactly the fixed summand has eigenvalue one. Hence $q$ is the characteristic polynomial of the restriction to the orthogonal complement. Cayley–Hamilton gives
$$
                      P=q(M)/q(1)=\sum_{t=0}^{D^2-1} b_t M^t .
$$
This works for periodic motion, for nonnormal averages and for a zero-dimensional complement. The coefficients are real. [Filter.lean](Filter.lean) checks the projection identity given the invariant splitting and $q(1)\ne0$.

A **sweep** implements this linear combination in expectations. Set $B=\sum_t|b_t|$. Choose $t$ with probability $|b_t|/B$, run $t$ forward steps on the first carrier and multiply the trial score by $B\mathrm{sgn}(b_t)$. Draw afresh at every sweep. No state with negative probability is required. The absolute score for $s$ sweeps is at most $B^s$ before any additional rescalings. A formal sweep cannot simply be used to prepare a physical state for a Bell experiment.

## 3. Recycle the same two carriers

Keep the first carrier. Refresh the second to $I/D$ at the beginning of every block. Multiply the score by every observed sign. For an incoming unnormalized operator $Y$ on the pair the resulting signed update is
$$
       J(Y)=\sum_{s=\pm1}s\frac{I+sS}{2}Y\frac{I+sS}{2}
             =\frac{SY+YS}{2}.
$$

| Block | Steps in time order | Output on each central component |
|---|---|---|
| $F$ | Sign, sweep on first, sign, discard second | Multiply by $f_i/D$ where $f_i=m_i/n_i$ |
| $C$ | Sign, sweep on first, sign, sweep on first, sign, discard second | Multiply by $c_i/D$ where $c_i=1/n_i^2$ |

To verify the table let the incoming signed average on the first be $\bigoplus_i x_i I_{A_i\otimes B_i}$. The first swap sends unequal ordered sector labels to the opposite order. On these terms the first sweep encounters an off-diagonal sector matrix and kills it. On equal labels omit the common factor $x_i/D$ and write the swaps of the two factors as $S_A,S_B$. With $n=n_i$ the successive operators are
$$
 I \xrightarrow{J} S_A S_B
 \xrightarrow{P_1} S_B/n
 \xrightarrow{J} S_A/n
 \xrightarrow{P_1} I/n^2
 \xrightarrow{J} S_A S_B/n^2 .
$$
Taking the partial trace after the second sign gives $m_i I/n$. After the third it gives $I/n^2$. [Gate.lean](Gate.lean) checks both chains with the factors of $n$ removed from each sweep. The output is again central. Individual branches need not be central. The signed sum has this property, so fresh independent choices allow iteration.

Starting with $I/D$, the mean of the final score for $u$ blocks of the first kind and $v$ of the second in any prescribed order is
$$
                 \frac{\sum_i n_i m_i f_i^u c_i^v}{D^{1+u+v}}.
$$
Averages of commutators with inverse-square dimension factors also occur in classical representation theory, for example in [Magee and Puder](https://arxiv.org/abs/1902.04873). The issue here is access to both factors using the same two physical carriers.

## 4. Read the whole list

Put $b=D^2+1$. Independently choose $F$ with probability $b/(b+1)$ and $C$ otherwise. The score mean after $h$ random blocks, multiplied by $D[D(b+1)]^h$, equals

```math
 \sum_i n_i m_i t_i^h,\qquad t_i=b\,m_i/n_i+1/n_i^2 .
```

These numbers are the power sums of exactly $D$ entries, one tag $t_i$ repeated $n_i m_i$ times per sector. Two distinct ratios differ by at least $1/D^2$. Multiplying by $b$ separates them by more than one, so adding the reciprocal square cannot undo this. For equal ratios the reciprocal square identifies $n_i$, then $m_i$.

Use Newton's recursion again on the $D$ means for $h=1,\ldots,D$. Find the exact multiplicity of each possible root by repeated division at the rational candidates with $nm\le D$. Divide its multiplicity by $nm$ to obtain the number of sectors of that type. This determines all storage sizes. [Label.lean](Label.lean) proves injectivity and a second route to uniqueness via separating moments on the union of two finite candidate supports. This alternative may use up to $2D-1$ as the highest moment. [Ledger.lean](Ledger.lean) proves the score recurrence and its power formula after inserting the block responses.

A calibration shot uses at most $D^2$ forward calls. A reconstruction shot needs at most $2D(D^2-1)$ calls and $3D$ swap measurements. The construction uses repeated fresh starts and classical arithmetic. With only one carrier at any time the initial mixed state is unchanged by every move, and there is no swap partner. Even the two four-level examples then remain indistinguishable. This proves minimal simultaneous carrier count for the stated reader.

## 5. Test one size directly

For $2\le k\le D$ set
$$
 W_k=\sum_i n_i m_i\prod_{j=1}^{k-1}(f_i^2-j^2 c_i)
     =\sum_i n_i m_i\prod_{j=1}^{k-1}\frac{m_i^2-j^2}{n_i^2}.
$$
At each $j$ take the linear combination $D^2$ times two successive $F$ blocks minus $j^2D$ times one $C$ block. Multiply the final mean by $D$. This gives $W_k$ by section 3. For an implementation randomize proportionally to the absolute coefficients and restore their sum with the appropriate sign. Every term with $`m_i<k`$ contains a zero factor. Every other term is positive. Thus
$$
                  W_k>0\quad\Longleftrightarrow\quad\max_i m_i\ge k.
$$
[Barrier.lean](Barrier.lean) and [Ledger.lean](Ledger.lean) check this criterion. The index in the code is $j=k-1$.

### Why a communication measurement detects a memory

For $k=2$ the response is
$$
 \lambda=\frac{W_2}{D^3-D}
         =\frac{1}{D^3-D}\sum_i\frac{m_i^3-m_i}{n_i}.
$$
Take three links independently averaged over the compact closure of the same history action. By common left invariance we may take the first to be identity and the others independent Haar draws $U,V$. Then [R483's response](../Draft-R483/Calibration.md) is

```math
 \frac{\mathbb E\mathrm{Re}\left[
 \mathrm{Tr}\,U\mathrm{Tr}(U^\dagger V)
   \overline{\mathrm{Tr}\,V}
 -\mathrm{Tr}(UV^\dagger U^\dagger V)\right]}{D^3-D}.
```

Indeed $`R=\mathbb E[\overline{\mathrm{Tr}\,U}\,U]`$ restricts to $f_i I$ by matrix coefficient orthogonality between inequivalent sectors, or by reading the entries of $P$. The first expected term is $\mathrm{Tr}(R^\dagger R)$. For the second average first over $U$, giving $\mathrm{Tr}(P(V^\dagger)V)$. Its expectation is $\sum_i m_i/n_i$ since each irreducible character has squared integral one. Subtracting gives precisely $W_2$. The same means result from any independent ensembles with the same single-carrier conjugation average, since each variable enters once in each orientation.

| Four-level device | Pairs $(n_i,m_i)$ | Mean of $FF$ | Mean of $C$ | $\lambda$ | Largest quantum dimension |
|---|---|---:|---:|---:|---:|
| Separate phase flips | Four times $(1,1)$ | $1/16$ | $1/4$ | $0$ | 1 |
| Two moves on the same factor | Once $(2,2)$ | $1/16$ | $1/16$ | $1/20$ | 2 |

This equality needs the stated averaging experiment. A fixed triple can produce either sign even in a device with no protected qubit. The individual reverse-order sign in [Every-pair](Every-pair.md) and the averaged link response answer different questions.

## 6. What the correspondence buys

* **Usable correlations.** [Access](Access.md) gives an explicit positive-probability preparation with no signed state synthesis. With independent arbitrary hidden words on every distributed carrier, the two parties can guarantee a CHSH value above two exactly when $\lambda>0$ and each party receives at least three carriers, under the specified swap controls. The second four-level device admits a finite experiment giving $51/20$ with herald probability $15/4096$. No actual Bell test was performed.
* **Waiting and error.** [Clock](Clock.md) turns the memory threshold into a monotone upper bound for a symmetric lazy walk. [Forward](Forward.md) gives a version for arbitrary forward generators with no reversal, at additional measurement cost. A sufficiently low score excludes protection. A high score can be transient. Exact root multiplicities can change discontinuously, so the algebraic calibration is unsuitable as a direct noisy estimator.
* **Irreversible steps.** [Noise](Noise.md) extends the reconstruction and uniform Bell criterion to independent unital channels. An explicit three-level failure shows the importance of that condition.
* **What the motions are.** [Scalar](Scalar.md) treats motions commuting up to phase. [Orientation](Orientation.md) gives the general comparison with additional temporary carriers. It determines labelled fixed motions up to individual phases, a common basis change and simultaneous complex conjugation. Neither result selects the physical generator family.

[Eight exact simulations](reader.txt) exercise the entire two-carrier procedure. They include nonnormal averages, periodic motion, a hidden basis and unequal multiplicities. The simulator works in an external basis to generate the probabilities. The calibration and inference routines receive only dimension and mean values. These examples test the calculations. They do not show that a physical interaction has an exactly protected factor or that every observer has these controls.
